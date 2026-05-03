/* =================================================================
   MASTERING GITHUB COPILOT — Quiz Engine v2
   One-question-per-page stepper · Reveal answer · Reveal explanation
   Score tracking · localStorage persistence
   ================================================================= */

(function () {
  'use strict';

  // ── Constants ────────────────────────────────────────────────
  var STORAGE_PREFIX = 'copilot-course-quiz-';

  // ── State ────────────────────────────────────────────────────
  var questions = [];
  var currentQ = 0;
  var chapterId = '';
  var container = null;      // the .quiz-container element
  var navEl = null;           // quiz navigation bar
  var scoreEl = null;         // score panel

  // ── Initialise ───────────────────────────────────────────────
  function init() {
    var metaChapter = document.querySelector('meta[name="chapter"]');
    chapterId = metaChapter
      ? metaChapter.getAttribute('content')
      : window.location.pathname.replace(/[^a-z0-9]/gi, '-');

    questions = Array.from(document.querySelectorAll('.quiz-question'));
    if (questions.length === 0) return;

    // Find (or create) the quiz container
    container = questions[0].parentElement;

    // Remove any old submit buttons or score elements from the HTML
    var oldSubmit = container.querySelector('.quiz-submit');
    if (oldSubmit) oldSubmit.remove();
    var oldScore = container.querySelector('.quiz-score');
    if (oldScore) oldScore.remove();

    // Hide all questions, show first
    questions.forEach(function (q) { q.classList.remove('active'); });

    // Build navigation bar (inserted before the first question)
    navEl = document.createElement('div');
    navEl.className = 'quiz-nav';
    navEl.innerHTML =
      '<button class="quiz-nav-btn" id="quiz-prev-btn">\u2190 Prev</button>' +
      '<span class="quiz-progress-text"><span class="current-q" id="quiz-curr">1</span> / ' + questions.length + '</span>' +
      '<button class="quiz-nav-btn" id="quiz-next-btn">Next \u2192</button>' +
      '<button class="quiz-nav-btn quiz-reset-btn" id="quiz-reset-btn" title="Reset Quiz">\u21bb Reset</button>';
    container.insertBefore(navEl, questions[0]);

    // Build score panel (hidden until all answered)
    scoreEl = document.createElement('div');
    scoreEl.className = 'quiz-score';
    scoreEl.style.display = 'none';
    scoreEl.innerHTML =
      '<div class="score-number" id="quiz-score-value">0 / ' + questions.length + '</div>' +
      '<p>Questions answered correctly</p>' +
      '<button class="quiz-nav-btn" id="quiz-retry-btn" style="margin-top:12px;">\u21bb Retry Quiz</button>';
    container.appendChild(scoreEl);

    // Wire up nav buttons
    document.getElementById('quiz-prev-btn').addEventListener('click', function () { showQuestion(currentQ - 1); });
    document.getElementById('quiz-next-btn').addEventListener('click', function () { showQuestion(currentQ + 1); });
    document.getElementById('quiz-retry-btn').addEventListener('click', retryQuiz);
    document.getElementById('quiz-reset-btn').addEventListener('click', retryQuiz);

    // Load saved progress
    var saved = loadProgress();

    // Set up each question
    questions.forEach(function (quiz, qIndex) {
      var options = quiz.querySelectorAll('.quiz-option');
      var correctAnswer = quiz.dataset.answer;
      var explanation = quiz.querySelector('.quiz-explanation');

      // Add action buttons (Reveal Answer + Show Explanation)
      var actionsDiv = document.createElement('div');
      actionsDiv.className = 'quiz-actions';
      actionsDiv.innerHTML =
        '<button class="quiz-reveal-btn" data-qi="' + qIndex + '">\uD83D\uDD0D Reveal Answer</button>' +
        '<button class="quiz-explain-btn" data-qi="' + qIndex + '" style="display:none;">\uD83D\uDCA1 Show Explanation</button>';
      quiz.appendChild(actionsDiv);

      var revealBtn = actionsDiv.querySelector('.quiz-reveal-btn');
      var explainBtn = actionsDiv.querySelector('.quiz-explain-btn');

      // Restore saved state
      if (saved && saved.answers && saved.answers[qIndex] !== undefined) {
        restoreQuestion(quiz, options, correctAnswer, explanation, saved.answers[qIndex], revealBtn, explainBtn);
      }

      // Option click: select (but don't reveal yet)
      options.forEach(function (option) {
        option.addEventListener('click', function () {
          if (quiz.dataset.answered === 'true') return;
          // Deselect siblings
          options.forEach(function (o) { o.classList.remove('selected'); });
          // Select this one
          option.classList.add('selected');
          quiz.dataset.selected = option.dataset.letter;
          // Enable the reveal button
          revealBtn.style.display = '';
        });
      });

      // Reveal Answer button
      revealBtn.addEventListener('click', function () {
        var selectedLetter = quiz.dataset.selected;
        if (!selectedLetter) return;

        quiz.dataset.answered = 'true';
        var isCorrect = selectedLetter === correctAnswer;

        options.forEach(function (o) {
          if (o.dataset.letter === selectedLetter) {
            o.classList.add(isCorrect ? 'correct' : 'incorrect');
          } else if (o.dataset.letter === correctAnswer && !isCorrect) {
            o.classList.add('correct');
          } else {
            o.classList.add('disabled');
          }
          o.classList.remove('selected');
        });

        // Hide reveal button, show explain button
        revealBtn.style.display = 'none';
        if (explanation) explainBtn.style.display = '';

        // Save
        saveAnswer(qIndex, selectedLetter);
        updateScore();
      });

      // Show Explanation button
      explainBtn.addEventListener('click', function () {
        if (explanation) explanation.classList.add('visible');
        explainBtn.style.display = 'none';
      });
    });

    // Show the first question
    showQuestion(0);
    updateScore();
  }

  // ── Show question at index ───────────────────────────────────
  function showQuestion(index) {
    if (index < 0 || index >= questions.length) {
      // If past the last question, show score
      if (index >= questions.length) showScorePanel();
      return;
    }
    currentQ = index;
    scoreEl.style.display = 'none';
    questions.forEach(function (q) { q.classList.remove('active'); });
    questions[currentQ].classList.add('active');

    // Update nav
    document.getElementById('quiz-curr').textContent = currentQ + 1;
    document.getElementById('quiz-prev-btn').disabled = (currentQ === 0);
    var nextBtn = document.getElementById('quiz-next-btn');
    if (currentQ === questions.length - 1) {
      nextBtn.textContent = 'See Score \u2192';
    } else {
      nextBtn.textContent = 'Next \u2192';
    }
  }

  // ── Score Panel ──────────────────────────────────────────────
  function showScorePanel() {
    questions.forEach(function (q) { q.classList.remove('active'); });
    updateScore();
    scoreEl.style.display = '';
  }

  function updateScore() {
    var scoreValEl = document.getElementById('quiz-score-value');
    if (!scoreValEl) return;

    var saved = loadProgress();
    var correct = 0;

    questions.forEach(function (quiz, i) {
      if (saved && saved.answers && saved.answers[i] === quiz.dataset.answer) {
        correct++;
      }
    });

    scoreValEl.textContent = correct + ' / ' + questions.length;

    if (correct === questions.length) {
      markChapterComplete();
    }
  }

  // ── Restore a question to saved state ────────────────────────
  function restoreQuestion(quiz, options, correctAnswer, explanation, savedLetter, revealBtn, explainBtn) {
    quiz.dataset.answered = 'true';
    quiz.dataset.selected = savedLetter;
    var isCorrect = savedLetter === correctAnswer;

    options.forEach(function (o) {
      if (o.dataset.letter === savedLetter) {
        o.classList.add(isCorrect ? 'correct' : 'incorrect');
      } else if (o.dataset.letter === correctAnswer && !isCorrect) {
        o.classList.add('correct');
      } else {
        o.classList.add('disabled');
      }
    });

    revealBtn.style.display = 'none';
    if (explanation) {
      explanation.classList.add('visible');
      explainBtn.style.display = 'none';
    }
  }

  // ── Retry ────────────────────────────────────────────────────
  function retryQuiz() {
    clearProgress();
    questions.forEach(function (quiz) {
      quiz.dataset.answered = '';
      quiz.dataset.selected = '';
      var options = quiz.querySelectorAll('.quiz-option');
      options.forEach(function (o) {
        o.classList.remove('correct', 'incorrect', 'disabled', 'selected');
      });
      var explanation = quiz.querySelector('.quiz-explanation');
      if (explanation) explanation.classList.remove('visible');
      var revealBtn = quiz.querySelector('.quiz-reveal-btn');
      if (revealBtn) revealBtn.style.display = '';
      var explainBtn = quiz.querySelector('.quiz-explain-btn');
      if (explainBtn) explainBtn.style.display = 'none';
    });
    scoreEl.style.display = 'none';
    showQuestion(0);
    updateScore();
  }

  // ── Persistence ──────────────────────────────────────────────
  function loadProgress() {
    try {
      var data = localStorage.getItem(STORAGE_PREFIX + chapterId);
      return data ? JSON.parse(data) : null;
    } catch (e) {
      return null;
    }
  }

  function saveAnswer(questionIndex, letter) {
    try {
      var data = loadProgress() || { answers: {} };
      data.answers[questionIndex] = letter;
      data.timestamp = Date.now();
      localStorage.setItem(STORAGE_PREFIX + chapterId, JSON.stringify(data));
    } catch (e) {
      /* localStorage unavailable */
    }
  }

  function clearProgress() {
    try {
      localStorage.removeItem(STORAGE_PREFIX + chapterId);
    } catch (e) {
      /* noop */
    }
  }

  function markChapterComplete() {
    try {
      var completedKey = 'copilot-course-completed';
      var completed = JSON.parse(localStorage.getItem(completedKey) || '[]');
      if (completed.indexOf(chapterId) === -1) {
        completed.push(chapterId);
        localStorage.setItem(completedKey, JSON.stringify(completed));
      }
    } catch (e) {
      /* noop */
    }
  }

  // ── Expose ───────────────────────────────────────────────────
  window.QuizEngine = { retryQuiz: retryQuiz };

  // ── Boot ─────────────────────────────────────────────────────
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
