/*
 * CyberHeaven University (CHU) — Open Campus Interactive Course & Dashboard App
 *
 * Powers:
 *   1. Course Assessment Widget (`#chu-campus-course` on docs/campus/courses/*.md):
 *      - 10-question interactive Practice Quiz with immediate feedback & explanations
 *      - 20-item Graded Exam composer (MCQ + numeric) with local draft persistence
 *        and prefilled GitHub Issue Form URL serialization (`e1=2;e2=3.14;...`)
 *      - Five-Phase Signature Lab Assignment viewer & prefilled GitHub Issue link
 *      - Safe MathJax v3 re-typesetting (`MathJax.typesetPromise`)
 *   2. Student Dashboard (`#chu-dashboard-app` on docs/campus/dashboard.md):
 *      - GitHub handle lookup fetching public `records/<user>/index.json` &
 *        `certificates/index.json` from raw.githubusercontent.com
 *      - Progress trackers by B.Sc. Year / Gates / Electives / EAC / M.Sc. Core & Tracks
 *      - Direct links to Cryptographic Verifier & Official Certificate SVGs
 *   3. Flagship Home Page progressive enhancements:
 *      - Respects `prefers-reduced-motion: reduce` for hero ambient video
 *      - Interactive 4-stage Open Campus flow switcher
 *
 * Security invariant: ZERO innerHTML with untrusted data; DOM builders + textContent only.
 */
(function () {
  "use strict";

  var REPO_OWNER = "timo123421";
  var REPO_NAME = "cyberheaven-university";
  var REPO_URL = "https://github.com/" + REPO_OWNER + "/" + REPO_NAME;
  var RAW_BASE = "https://raw.githubusercontent.com/" + REPO_OWNER + "/" + REPO_NAME + "/main/";

  // Canonical CHU v1.1 program unit groups for Student Dashboard progress trackers
  var PROGRAM_BUCKETS = [
    {
      id: "bsc-y1",
      label: "B.Sc. Year 1 (12 Units + GATE-I)",
      codes: [
        "MTH-111", "MTH-112", "PRG-111", "SYS-111", "SEC-111", "GLP-111",
        "MTH-121", "STA-121", "PRG-121", "PRG-122", "NET-121", "GLP-122", "GATE-I"
      ]
    },
    {
      id: "bsc-y2",
      label: "B.Sc. Year 2 (12 Units + GATE-II)",
      codes: [
        "MTH-211", "STA-211", "PRG-211", "SYS-211", "NET-211", "SEC-211",
        "MTH-221", "PRG-221", "SYS-221", "SEC-221", "AIS-221", "GLP-221", "GATE-II"
      ]
    },
    {
      id: "bsc-y3",
      label: "B.Sc. Year 3 (12 Units + GATE-III)",
      codes: [
        "FRG-251", "STA-311", "SYS-311", "SEC-311", "SEC-312", "AIS-311",
        "PRG-321", "SYS-321", "SYS-322", "SEC-321", "SEC-322", "GLP-321", "GATE-III"
      ]
    },
    {
      id: "bsc-y4",
      label: "B.Sc. Year 4 Core (9 Units + 2 Electives + GATE-IV)",
      codes: [
        "FRG-351", "SEC-411", "AIS-411", "GLP-411", "FRG-412",
        "SEC-421", "SYS-421", "GLP-421", "FRG-421", "GATE-IV"
      ],
      electiveTarget: 2
    },
    {
      id: "eac-physics",
      label: "Optional ABET EAC Physics (+16 ECTS)",
      codes: ["PHY-131", "PHY-231", "PHY-331"]
    },
    {
      id: "msc-core",
      label: "M.Sc. FCAD Universal Core + Capstone",
      codes: ["CHU-501", "CHU-502", "CHU-503", "CHU-504", "CHU-701", "CHU-702"]
    },
    {
      id: "msc-seminars",
      label: "M.Sc. Cross-Track Seminars (4 of 6 Required)",
      codes: ["CHU-6S1", "CHU-6S2", "CHU-6S3", "CHU-6S4", "CHU-6S5", "CHU-6S6"],
      requiredCount: 4
    }
  ];

  var ELECTIVE_CODES = [
    "ELC-401", "ELC-402", "ELC-403", "ELC-404", "ELC-405", "ELC-406",
    "ELC-407", "ELC-408", "ELC-409", "ELC-410", "ELC-411", "ELC-412"
  ];

  var MSC_TRACKS = [
    { key: "A", label: "M.Sc. Track A: Autonomous AI & CRS", codes: ["CHU-6A1", "CHU-6A2", "CHU-6A3", "CHU-6A4", "CHU-6A5", "CHU-6A6"] },
    { key: "B", label: "M.Sc. Track B: PQC & PETs", codes: ["CHU-6B1", "CHU-6B2", "CHU-6B3", "CHU-6B4", "CHU-6B5", "CHU-6B6"] },
    { key: "C", label: "M.Sc. Track C: Silicon, CPS & Space", codes: ["CHU-6C1", "CHU-6C2", "CHU-6C3", "CHU-6C4", "CHU-6C5", "CHU-6C6"] },
    { key: "D", label: "M.Sc. Track D: Formal Verification & OS", codes: ["CHU-6D1", "CHU-6D2", "CHU-6D3", "CHU-6D4", "CHU-6D5", "CHU-6D6"] },
    { key: "E", label: "M.Sc. Track E: Offensive Research & Supply Chain", codes: ["CHU-6E1", "CHU-6E2", "CHU-6E3", "CHU-6E4", "CHU-6E5", "CHU-6E6"] },
    { key: "F", label: "M.Sc. Track F: Resilience, Law & Crisis", codes: ["CHU-6F1", "CHU-6F2", "CHU-6F3", "CHU-6F4", "CHU-6F5", "CHU-6F6"] }
  ];

  function isSafeUrl(url) {
    return (
      typeof url === "string" &&
      (url.startsWith("https://") ||
        url.startsWith("http://localhost") ||
        url.startsWith("http://127.0.0.1") ||
        url.startsWith("/") ||
        url.startsWith("./") ||
        url.startsWith("../") ||
        url.startsWith("#"))
    );
  }

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    if (attrs) {
      var keys = Object.keys(attrs);
      for (var i = 0; i < keys.length; i++) {
        var k = keys[i];
        var v = attrs[k];
        if (v === null || v === undefined || v === false) {
          continue;
        }
        if (k === "className") {
          node.className = v;
        } else if (k === "textContent") {
          node.textContent = String(v);
        } else if (k === "href" || k === "src") {
          if (isSafeUrl(String(v))) {
            node.setAttribute(k, String(v));
          }
        } else {
          node.setAttribute(k, String(v));
        }
      }
    }
    if (text !== undefined && text !== null) {
      node.textContent = String(text);
    }
    return node;
  }

  function typesetMath(targetEl) {
    if (typeof window !== "undefined" && window.MathJax && typeof window.MathJax.typesetPromise === "function") {
      try {
        window.MathJax.typesetPromise(targetEl ? [targetEl] : undefined).catch(function () {
          // Ignore transient MathJax queue cancellations.
        });
      } catch (_) {
        // Ignore if MathJax has not finished booting yet.
      }
    }
  }

  function buildDiscussionUrl(courseCode, courseTitle) {
    var titlePrefix = "[" + courseCode + "] ";
    var params = new URLSearchParams();
    params.set("category", "q-a");
    params.set("title", titlePrefix + (courseTitle ? "Question about " + courseTitle : "Course Question"));
    return REPO_URL + "/discussions/new?" + params.toString();
  }

  function buildExamIssueUrl(courseCode, serializedAnswers) {
    var params = new URLSearchParams();
    params.set("template", "exam-submission.yml");
    params.set("labels", "exam-submission");
    params.set("course_code", courseCode);
    params.set("answers", serializedAnswers);
    return REPO_URL + "/issues/new?" + params.toString();
  }

  function buildAssignmentIssueUrl(courseCode) {
    var params = new URLSearchParams();
    params.set("template", "assignment-submission.yml");
    params.set("labels", "assignment-submission");
    params.set("course_code", courseCode);
    return REPO_URL + "/issues/new?" + params.toString();
  }

  function isValidGithubLogin(login) {
    return typeof login === "string" && /^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$/.test(login);
  }

  function safeStorageGet(key) {
    try {
      return window.localStorage.getItem(key);
    } catch (_) {
      return null;
    }
  }

  function safeStorageSet(key, val) {
    try {
      window.localStorage.setItem(key, val);
    } catch (_) {
      // Storage unavailable (private browsing / quota).
    }
  }

  function safeStorageRemove(key) {
    try {
      window.localStorage.removeItem(key);
    } catch (_) {
      // Ignore.
    }
  }

  // =========================================================================
  // 1. Course Assessment Widget (`#chu-campus-course`)
  // =========================================================================
  async function initCourseCampus() {
    var mount = document.getElementById("chu-campus-course");
    if (!mount || mount.getAttribute("data-initialized") === "true") {
      return;
    }
    mount.setAttribute("data-initialized", "true");

    var codeAttr = (mount.getAttribute("data-course") || "").trim();
    var jsonUrl = (mount.getAttribute("data-json") || "").trim();
    if (!jsonUrl && codeAttr) {
      jsonUrl = "../../data/" + codeAttr.toLowerCase() + ".json";
    }

    mount.textContent = "";
    mount.appendChild(el("div", { className: "chu-loading" }, "Loading interactive Open Campus practice quiz, graded exam, and assignment brief\u2026"));

    if (!isSafeUrl(jsonUrl)) {
      mount.textContent = "";
      mount.appendChild(el("div", { className: "chu-alert chu-alert--error" }, "Invalid course assessment data URL."));
      return;
    }

    var data;
    try {
      var resp = await fetch(jsonUrl, { cache: "no-cache" });
      if (!resp.ok) {
        throw new Error("HTTP " + resp.status + " loading " + jsonUrl);
      }
      data = await resp.json();
    } catch (err) {
      mount.textContent = "";
      var errBox = el("div", { className: "chu-alert chu-alert--error" });
      errBox.appendChild(el("h3", null, "Assessment Data Unavailable"));
      errBox.appendChild(
        el(
          "p",
          null,
          "Could not load the public assessment payload for " +
            (codeAttr || "this course") +
            " (" +
            err.message +
            ")."
        )
      );
      mount.appendChild(errBox);
      return;
    }

    mount.textContent = "";
    var courseCode = data.code || codeAttr;
    var courseTitle = data.title || "";

    // Header Summary Bar
    var header = el("div", { className: "chu-course-banner" });
    var metaCol = el("div", { className: "chu-course-banner__meta" });
    var eyebrow = el("div", { className: "chu-course-banner__eyebrow" });
    eyebrow.appendChild(el("span", { className: "chu-badge chu-badge--teal" }, courseCode));
    if (data.ects !== undefined) {
      eyebrow.appendChild(el("span", { className: "chu-badge chu-badge--slate" }, data.ects + " ECTS"));
    }
    if (data.ai_tier) {
      eyebrow.appendChild(el("span", { className: "chu-badge chu-badge--amber" }, data.ai_tier));
    }
    metaCol.appendChild(eyebrow);
    metaCol.appendChild(el("p", { className: "chu-course-banner__title" }, courseTitle));
    header.appendChild(metaCol);

    var headerActions = el("div", { className: "chu-course-banner__actions" });
    if (data.course_page && isSafeUrl(data.course_page)) {
      headerActions.appendChild(el("a", { href: data.course_page, className: "chu-btn chu-btn--secondary" }, "Full Course Syllabus"));
    }
    headerActions.appendChild(
      el(
        "a",
        {
          href: buildDiscussionUrl(courseCode, courseTitle),
          target: "_blank",
          rel: "noopener noreferrer",
          className: "chu-btn chu-btn--hero-ghost",
        },
        "Ask a Question (Q&A)"
      )
    );
    header.appendChild(headerActions);
    mount.appendChild(header);

    // Tab Navigation
    var tabBar = el("div", { className: "chu-tabs-bar", role: "tablist" });
    var practiceCount = Array.isArray(data.practice) ? data.practice.length : 0;
    var examItems = (data.exam && Array.isArray(data.exam.items)) ? data.exam.items : [];
    var tabDefs = [
      { id: "practice", label: "1. Practice Quiz (" + practiceCount + " MCQs)" },
      { id: "exam", label: "2. Graded Exam (" + examItems.length + " Items)" },
      { id: "assignment", label: "3. Signature Lab Assignment" }
    ];

    var panels = {};
    var tabButtons = {};

    function setActiveTab(activeId) {
      for (var i = 0; i < tabDefs.length; i++) {
        var tid = tabDefs[i].id;
        var isAct = tid === activeId;
        tabButtons[tid].className = "chu-tab-btn" + (isAct ? " is-active" : "");
        tabButtons[tid].setAttribute("aria-selected", isAct ? "true" : "false");
        panels[tid].hidden = !isAct;
      }
      typesetMath(panels[activeId]);
    }

    for (var t = 0; t < tabDefs.length; t++) {
      (function (def) {
        var btn = el("button", {
          type: "button",
          role: "tab",
          className: "chu-tab-btn",
          "aria-selected": "false",
        }, def.label);
        btn.addEventListener("click", function () {
          setActiveTab(def.id);
        });
        tabButtons[def.id] = btn;
        tabBar.appendChild(btn);

        var pane = el("section", { className: "chu-tab-panel", role: "tabpanel" });
        pane.hidden = true;
        panels[def.id] = pane;
      })(tabDefs[t]);
    }

    mount.appendChild(tabBar);
    mount.appendChild(panels.practice);
    mount.appendChild(panels.exam);
    mount.appendChild(panels.assignment);

    // --- Build Practice Quiz Panel ---
    buildPracticePanel(panels.practice, data.practice || []);

    // --- Build Graded Exam Panel ---
    buildExamPanel(panels.exam, courseCode, data.exam || { pass_mark: 0.7, items: [] });

    // --- Build Assignment Panel ---
    buildAssignmentPanel(panels.assignment, courseCode, courseTitle, data.assignment || null);

    // Respect URL hash (#exam or #assignment)
    var hash = (window.location.hash || "").replace("#", "").toLowerCase();
    if (hash === "exam" || hash === "assignment") {
      setActiveTab(hash);
    } else {
      setActiveTab("practice");
    }
  }

  function buildPracticePanel(panel, items) {
    panel.textContent = "";
    var state = {}; // id -> selected option index

    var scoreBar = el("div", { className: "chu-quiz-scorebar" });
    var scoreText = el("strong", null, "Practice Progress: 0 / " + items.length + " answered \u2022 0 correct");
    var resetBtn = el("button", { type: "button", className: "chu-btn chu-btn--ghost" }, "Reset Practice Quiz");
    scoreBar.appendChild(scoreText);
    scoreBar.appendChild(resetBtn);
    panel.appendChild(scoreBar);

    var listWrap = el("div", null);
    panel.appendChild(listWrap);

    function updateScore() {
      var answered = 0;
      var correct = 0;
      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        if (state[it.id] !== undefined) {
          answered += 1;
          if (state[it.id] === it.answer) {
            correct += 1;
          }
        }
      }
      scoreText.textContent =
        "Practice Progress: " + answered + " / " + items.length + " answered \u2022 " + correct + " correct";
    }

    function renderItems() {
      listWrap.textContent = "";
      for (var i = 0; i < items.length; i++) {
        (function (item, idx) {
          var card = el("div", { className: "chu-question-card" });
          var head = el("div", { className: "chu-question-card__head" });
          head.appendChild(el("span", { className: "chu-badge chu-badge--teal" }, "Practice " + (idx + 1) + " (" + item.id + ")"));
          card.appendChild(head);

          card.appendChild(el("p", { className: "chu-question-card__prompt" }, item.prompt));

          var optList = el("div", { className: "chu-options-list" });
          var feedbackEl = el("div", { className: "chu-feedback" });
          feedbackEl.hidden = true;

          var optionLabels = [];
          var opts = Array.isArray(item.options) ? item.options : [];
          for (var oi = 0; oi < opts.length; oi++) {
            (function (optIndex, optText) {
              var lbl = el("label", { className: "chu-option-label" });
              var radio = el("input", {
                type: "radio",
                name: "chu-practice-" + item.id,
                value: String(optIndex),
              });
              lbl.appendChild(radio);
              lbl.appendChild(el("span", null, optText));
              optionLabels.push(lbl);

              radio.addEventListener("change", function () {
                state[item.id] = optIndex;
                var isRight = optIndex === item.answer;
                for (var j = 0; j < optionLabels.length; j++) {
                  optionLabels[j].className = "chu-option-label";
                  if (j === item.answer) {
                    optionLabels[j].className += " is-correct";
                  } else if (j === optIndex && !isRight) {
                    optionLabels[j].className += " is-wrong";
                  }
                }
                feedbackEl.hidden = false;
                feedbackEl.className = "chu-feedback " + (isRight ? "chu-feedback--correct" : "chu-feedback--wrong");
                feedbackEl.textContent = "";
                feedbackEl.appendChild(el("strong", null, isRight ? "Correct. " : "Not quite. "));
                feedbackEl.appendChild(document.createTextNode(item.explanation || ""));
                updateScore();
                typesetMath(feedbackEl);
              });

              optList.appendChild(lbl);
            })(oi, opts[oi]);
          }

          card.appendChild(optList);
          card.appendChild(feedbackEl);
          listWrap.appendChild(card);
        })(items[i], i);
      }
      typesetMath(listWrap);
    }

    resetBtn.addEventListener("click", function () {
      state = {};
      updateScore();
      renderItems();
    });

    renderItems();
  }

  function buildExamPanel(panel, courseCode, examObj) {
    panel.textContent = "";
    var items = Array.isArray(examObj.items) ? examObj.items : [];
    var passPct = Math.round((examObj.pass_mark || 0.7) * 100);
    var storageKey = "chu_exam_draft_" + courseCode;

    var info = el("div", { className: "chu-alert chu-alert--info" });
    info.appendChild(el("h3", null, "Graded Online Exam Rules (Open-Book Open Campus)"));
    info.appendChild(
      el(
        "p",
        null,
        "Passing threshold: " +
          passPct +
          "% (" +
          Math.ceil((examObj.pass_mark || 0.7) * items.length) +
          " / " +
          items.length +
          "). Maximum 3 graded attempts per course in any rolling 24-hour window. " +
          "Answer keys are encrypted in GitHub Actions and never sent to your browser. Your answers below save locally in this browser until you submit via GitHub Issue."
      )
    );
    panel.appendChild(info);

    var draft = {};
    try {
      var saved = safeStorageGet(storageKey);
      if (saved) {
        draft = JSON.parse(saved) || {};
      }
    } catch (_) {
      draft = {};
    }

    var progressBar = el("div", { className: "chu-quiz-scorebar" });
    var progressLabel = el("strong", null, "Answered: 0 / " + items.length);
    var clearBtn = el("button", { type: "button", className: "chu-btn chu-btn--ghost" }, "Clear Draft");
    progressBar.appendChild(progressLabel);
    progressBar.appendChild(clearBtn);
    panel.appendChild(progressBar);

    var listWrap = el("div", null);
    panel.appendChild(listWrap);

    var submitBox = el("div", { className: "chu-exam-submit-box" });
    submitBox.appendChild(el("h3", null, "Submit Graded Exam via GitHub"));
    submitBox.appendChild(
      el(
        "p",
        null,
        "Clicking below opens a prefilled GitHub Issue Form with your serialized answers. Confirm your public verification consent checkbox and click 'Submit new issue' — our automated grader will score your attempt and update your public record within ~60 seconds."
      )
    );
    var previewEl = el("div", { className: "chu-answer-preview" }, "(No answers entered yet)");
    submitBox.appendChild(previewEl);

    var btnRow = el("div", { className: "chu-course-banner__actions" });
    var submitLink = el("a", {
      href: buildExamIssueUrl(courseCode, ""),
      target: "_blank",
      rel: "noopener noreferrer",
      className: "chu-btn chu-btn--primary",
    }, "Open Prefilled Exam Submission Issue");
    var copyBtn = el("button", { type: "button", className: "chu-btn chu-btn--hero-ghost" }, "Copy Answer String");
    btnRow.appendChild(submitLink);
    btnRow.appendChild(copyBtn);
    submitBox.appendChild(btnRow);

    var warnEl = el("p", { className: "chu-mono" }, "");
    warnEl.style.marginTop = "0.65rem";
    warnEl.style.fontSize = "0.78rem";
    warnEl.style.color = "#fbbf24";
    submitBox.appendChild(warnEl);
    panel.appendChild(submitBox);

    function serializeAnswers() {
      var parts = [];
      var count = 0;
      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        var val = draft[it.id];
        if (val !== undefined && String(val).trim() !== "") {
          var cleanVal = String(val).trim().replace(/[;\s]+/g, "");
          if (cleanVal !== "") {
            parts.push(it.id + "=" + cleanVal);
            count += 1;
          }
        }
      }
      return { serialized: parts.join(";"), count: count };
    }

    function syncSubmitState() {
      safeStorageSet(storageKey, JSON.stringify(draft));
      var res = serializeAnswers();
      progressLabel.textContent = "Answered: " + res.count + " / " + items.length;
      previewEl.textContent = res.serialized || "(No answers entered yet)";
      submitLink.setAttribute("href", buildExamIssueUrl(courseCode, res.serialized));
      if (res.count < items.length) {
        warnEl.textContent =
          (items.length - res.count) +
          " item(s) still unanswered. Unanswered items are scored as incorrect.";
      } else {
        warnEl.textContent = "All " + items.length + " items answered \u2014 ready for GitHub Actions grading.";
      }
    }

    copyBtn.addEventListener("click", function () {
      var res = serializeAnswers();
      if (navigator.clipboard && navigator.clipboard.writeText && res.serialized) {
        navigator.clipboard.writeText(res.serialized).then(function () {
          copyBtn.textContent = "Copied!";
          setTimeout(function () {
            copyBtn.textContent = "Copy Answer String";
          }, 1800);
        });
      }
    });

    function renderExamItems() {
      listWrap.textContent = "";
      for (var i = 0; i < items.length; i++) {
        (function (item, idx) {
          var card = el("div", { className: "chu-question-card" });
          var head = el("div", { className: "chu-question-card__head" });
          head.appendChild(
            el("span", { className: "chu-badge chu-badge--amber" }, "Exam " + (idx + 1) + " (" + item.id + ")")
          );
          head.appendChild(
            el("span", { className: "chu-badge chu-badge--slate" }, item.type === "numeric" ? "Numeric" : "MCQ")
          );
          card.appendChild(head);
          card.appendChild(el("p", { className: "chu-question-card__prompt" }, item.prompt));

          if (item.type === "numeric") {
            var numInput = el("input", {
              type: "text",
              inputmode: "decimal",
              className: "chu-input chu-mono",
              placeholder: "Enter numeric value (e.g. 42 or 3.14)",
              value: draft[item.id] !== undefined ? String(draft[item.id]) : "",
            });
            numInput.addEventListener("input", function () {
              var v = numInput.value.trim();
              if (v === "") {
                delete draft[item.id];
              } else {
                draft[item.id] = v;
              }
              syncSubmitState();
            });
            card.appendChild(numInput);
          } else {
            var optList = el("div", { className: "chu-options-list" });
            var opts = Array.isArray(item.options) ? item.options : [];
            for (var oi = 0; oi < opts.length; oi++) {
              (function (optIndex, optText) {
                var lbl = el("label", { className: "chu-option-label" });
                var radio = el("input", {
                  type: "radio",
                  name: "chu-exam-" + item.id,
                  value: String(optIndex),
                });
                if (String(draft[item.id]) === String(optIndex)) {
                  radio.checked = true;
                }
                radio.addEventListener("change", function () {
                  draft[item.id] = String(optIndex);
                  syncSubmitState();
                });
                lbl.appendChild(radio);
                lbl.appendChild(el("span", null, optText));
                optList.appendChild(lbl);
              })(oi, opts[oi]);
            }
            card.appendChild(optList);
          }
          listWrap.appendChild(card);
        })(items[i], i);
      }
      syncSubmitState();
      typesetMath(listWrap);
    }

    clearBtn.addEventListener("click", function () {
      draft = {};
      safeStorageRemove(storageKey);
      renderExamItems();
    });

    renderExamItems();
  }

  function buildAssignmentPanel(panel, courseCode, courseTitle, assignment) {
    panel.textContent = "";
    if (!assignment) {
      panel.appendChild(el("div", { className: "chu-empty-state" }, "No assignment metadata found for this course."));
      return;
    }

    var card = el("div", { className: "chu-panel" });
    card.appendChild(el("span", { className: "chu-badge chu-badge--teal" }, "Five-Phase Signature Lab Assignment"));
    card.appendChild(el("h3", null, assignment.title || courseCode + " Assignment"));
    card.appendChild(el("p", null, assignment.brief || ""));

    if (Array.isArray(assignment.deliverables) && assignment.deliverables.length > 0) {
      card.appendChild(el("h4", null, "Required Public Repository Deliverables"));
      var ul = el("ul", null);
      for (var i = 0; i < assignment.deliverables.length; i++) {
        var li = el("li", null);
        li.appendChild(el("code", null, assignment.deliverables[i]));
        ul.appendChild(li);
      }
      card.appendChild(ul);
    }

    if (Array.isArray(assignment.report_headings) && assignment.report_headings.length > 0) {
      card.appendChild(
        el(
          "h4",
          null,
          "Required Headings in report.md (Minimum " + (assignment.min_report_words || 500) + " Prose Words)"
        )
      );
      var hList = el("ul", null);
      for (var h = 0; h < assignment.report_headings.length; h++) {
        var hLi = el("li", null);
        hLi.appendChild(el("code", null, assignment.report_headings[h]));
        hList.appendChild(hLi);
      }
      card.appendChild(hList);
    }

    if (Array.isArray(assignment.rubric) && assignment.rubric.length > 0) {
      card.appendChild(el("h4", null, "Evaluation Rubric (100 Points)"));
      var tbl = el("table", null);
      var thead = el("thead", null);
      var hr = el("tr", null);
      hr.appendChild(el("th", null, "Criterion"));
      hr.appendChild(el("th", null, "Weight"));
      thead.appendChild(hr);
      tbl.appendChild(thead);

      var tbody = el("tbody", null);
      for (var r = 0; r < assignment.rubric.length; r++) {
        var row = el("tr", null);
        row.appendChild(el("td", null, assignment.rubric[r].criterion));
        row.appendChild(el("td", { className: "chu-mono" }, assignment.rubric[r].weight + "%"));
        tbody.appendChild(row);
      }
      tbl.appendChild(tbody);
      card.appendChild(tbl);
    }

    var actionRow = el("div", { className: "chu-verify-actions" });
    actionRow.appendChild(
      el(
        "a",
        {
          href: buildAssignmentIssueUrl(courseCode),
          target: "_blank",
          rel: "noopener noreferrer",
          className: "chu-btn chu-btn--amber",
        },
        "Submit Assignment Repo via GitHub Issue"
      )
    );
    actionRow.appendChild(
      el(
        "a",
        {
          href: buildDiscussionUrl(courseCode, courseTitle),
          target: "_blank",
          rel: "noopener noreferrer",
          className: "chu-btn chu-btn--ghost",
        },
        "Ask a Question (GitHub Q&A)"
      )
    );
    card.appendChild(actionRow);
    panel.appendChild(card);
    typesetMath(panel);
  }

  // =========================================================================
  // 2. Student Dashboard (`#chu-dashboard-app` on docs/campus/dashboard.md)
  // =========================================================================
  function initDashboardApp() {
    var mount = document.getElementById("chu-dashboard-app");
    if (!mount || mount.getAttribute("data-initialized") === "true") {
      return;
    }
    mount.setAttribute("data-initialized", "true");
    mount.textContent = "";

    var panel = el("div", { className: "chu-panel" });
    var form = el("form", { className: "chu-inline-form", id: "chu-dashboard-form" });
    form.appendChild(el("label", { for: "chu-gh-user-input", className: "chu-sr-only" }, "GitHub Username"));
    var input = el("input", {
      id: "chu-gh-user-input",
      type: "text",
      className: "chu-input chu-mono",
      placeholder: "Enter GitHub username (e.g. octocat)",
      autocomplete: "username",
      spellcheck: "false",
    });
    var btn = el("button", { type: "submit", className: "chu-btn chu-btn--primary" }, "Load Student Record");
    form.appendChild(input);
    form.appendChild(btn);
    panel.appendChild(form);
    mount.appendChild(panel);

    var output = el("div", { id: "chu-dashboard-output" });
    mount.appendChild(output);

    async function loadUser(rawHandle) {
      var handle = (rawHandle || "").trim().replace(/^@/, "");
      output.textContent = "";
      if (!isValidGithubLogin(handle)) {
        output.appendChild(
          el("div", { className: "chu-alert chu-alert--warn" }, "Enter a valid GitHub username (alphanumeric and hyphens, max 39 chars).")
        );
        return;
      }

      safeStorageSet("chu_dashboard_last_user", handle);
      output.appendChild(el("div", { className: "chu-loading" }, "Loading public Open Campus progress for @" + handle + "\u2026"));

      var loginLower = handle.toLowerCase();
      var indexUrl = RAW_BASE + "records/" + encodeURIComponent(loginLower) + "/index.json";
      var certIndexUrl = RAW_BASE + "certificates/index.json";

      try {
        var userResp = await fetch(indexUrl, { cache: "no-store" });
        if (userResp.status === 404) {
          output.textContent = "";
          var empty = el("div", { className: "chu-alert chu-alert--info" });
          empty.appendChild(el("h3", null, "No Public Open Campus Record Found for @" + handle));
          empty.appendChild(
            el(
              "p",
              null,
              "No graded exams or accepted assignments have been recorded under this GitHub handle yet. " +
                "Pick any of the 115 courses in the Open Campus Course Index to take your first Practice Quiz or Graded Exam."
            )
          );
          var cta = el("div", { className: "chu-verify-actions" });
          cta.appendChild(el("a", { href: "../courses/", className: "chu-btn chu-btn--primary" }, "Browse 115 Open Campus Courses"));
          empty.appendChild(cta);
          output.appendChild(empty);
          return;
        }
        if (!userResp.ok) {
          throw new Error("HTTP " + userResp.status + " fetching student record");
        }
        var record = await userResp.json();

        // Also fetch public certificates/index.json as optional supplementary lookup
        var globalCerts = [];
        try {
          var ciResp = await fetch(certIndexUrl, { cache: "no-store" });
          if (ciResp.ok) {
            var ciJson = await ciResp.json();
            if (Array.isArray(ciJson)) {
              globalCerts = ciJson;
            } else if (ciJson && Array.isArray(ciJson.certificates)) {
              globalCerts = ciJson.certificates;
            } else if (ciJson && ciJson.certificates && typeof ciJson.certificates === "object") {
              globalCerts = Object.keys(ciJson.certificates).map(function (cid) {
                var entry = ciJson.certificates[cid] || {};
                if (!entry.certificate_id) {
                  entry.certificate_id = cid;
                }
                return entry;
              });
            }
          }
        } catch (_) {
          // Optional fallback.
        }

        renderDashboardRecord(output, record, globalCerts);
      } catch (err) {
        output.textContent = "";
        output.appendChild(el("div", { className: "chu-alert chu-alert--error" }, "Error loading student record: " + err.message));
      }
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var val = input.value.trim().replace(/^@/, "");
      if (val && window.history && window.history.replaceState) {
        var nextUrl = new URL(window.location.href);
        nextUrl.searchParams.set("user", val);
        window.history.replaceState(null, "", nextUrl.toString());
      }
      loadUser(val);
    });

    var params = new URLSearchParams(window.location.search);
    var initialUser = params.get("user") || safeStorageGet("chu_dashboard_last_user") || "";
    if (initialUser && isValidGithubLogin(initialUser)) {
      input.value = initialUser;
      loadUser(initialUser);
    } else {
      var intro = el("div", { className: "chu-empty-state" });
      intro.appendChild(
        el(
          "p",
          null,
          "Enter any GitHub username above to view their public CyberHeaven University Open Campus course progress, exam results, accepted assignments, and Ed25519-signed certificates."
        )
      );
      output.appendChild(intro);
    }
  }

  function renderDashboardRecord(container, record, globalCerts) {
    container.textContent = "";
    var coursesMap = (record && record.courses && typeof record.courses === "object") ? record.courses : {};
    var courseKeys = Object.keys(coursesMap).sort();

    var completedSet = {};
    var examsPassed = 0;
    var assignmentsAccepted = 0;
    var completedCount = 0;

    for (var i = 0; i < courseKeys.length; i++) {
      var c = coursesMap[courseKeys[i]];
      if (c && c.exam_passed) {
        examsPassed += 1;
      }
      if (c && c.assignment_accepted) {
        assignmentsAccepted += 1;
      }
      if (c && c.completed) {
        completedCount += 1;
        completedSet[courseKeys[i].toUpperCase()] = true;
      }
    }

    // Merge certificates from user index + any matching entries in global index
    var certs = Array.isArray(record.certificates) ? record.certificates.slice() : [];
    var seenCertIds = {};
    for (var ci = 0; ci < certs.length; ci++) {
      if (certs[ci] && certs[ci].certificate_id) {
        seenCertIds[certs[ci].certificate_id] = true;
      }
    }
    var userLower = String(record.github_login || "").toLowerCase();
    for (var gi = 0; gi < globalCerts.length; gi++) {
      var gc = globalCerts[gi];
      if (
        gc &&
        gc.certificate_id &&
        !seenCertIds[gc.certificate_id] &&
        String(gc.github_login || "").toLowerCase() === userLower
      ) {
        certs.push(gc);
        seenCertIds[gc.certificate_id] = true;
      }
    }

    // Learner Header Banner
    var header = el("div", { className: "chu-course-banner" });
    var meta = el("div", { className: "chu-course-banner__meta" });
    var eyebrow = el("div", { className: "chu-course-banner__eyebrow" });
    eyebrow.appendChild(el("span", { className: "chu-badge chu-badge--teal" }, "@" + (record.github_login || "learner")));
    if (record.updated_at) {
      eyebrow.appendChild(el("span", { className: "chu-badge chu-badge--slate" }, "Updated " + String(record.updated_at).slice(0, 10)));
    }
    meta.appendChild(eyebrow);
    meta.appendChild(el("p", { className: "chu-course-banner__title" }, record.display_name || "@" + record.github_login));
    header.appendChild(meta);
    container.appendChild(header);

    // Top Summary Stat Cards
    var statsRow = el("div", { className: "chu-stats-row" });
    var statDefs = [
      [String(completedCount), "Courses Completed"],
      [String(examsPassed), "Graded Exams Passed"],
      [String(assignmentsAccepted), "Assignments Accepted"],
      [String(certs.length), "Verifiable Certificates"]
    ];
    for (var s = 0; s < statDefs.length; s++) {
      var sc = el("div", { className: "chu-stat-card" });
      sc.appendChild(el("div", { className: "chu-stat-card__num" }, statDefs[s][0]));
      sc.appendChild(el("div", { className: "chu-stat-card__label" }, statDefs[s][1]));
      statsRow.appendChild(sc);
    }
    container.appendChild(statsRow);

    // Program & Year Progress Bars
    container.appendChild(el("h2", null, "Program & Year-Level Progress"));
    var progGrid = el("div", { className: "chu-progress-list" });

    var electivesDone = 0;
    for (var ek = 0; ek < ELECTIVE_CODES.length; ek++) {
      if (completedSet[ELECTIVE_CODES[ek]]) {
        electivesDone += 1;
      }
    }

    for (var b = 0; b < PROGRAM_BUCKETS.length; b++) {
      var bucket = PROGRAM_BUCKETS[b];
      var done = 0;
      for (var k = 0; k < bucket.codes.length; k++) {
        if (completedSet[bucket.codes[k]]) {
          done += 1;
        }
      }
      var total = bucket.requiredCount || bucket.codes.length;
      if (bucket.electiveTarget) {
        done += Math.min(electivesDone, bucket.electiveTarget);
        total += bucket.electiveTarget;
      }
      var pct = Math.min(100, Math.round((done / total) * 100));
      progGrid.appendChild(makeProgressCard(bucket.label, done, total, pct));
    }

    // Also render any M.Sc. Track where user has >=1 completed unit (or Track A if none yet)
    var shownAnyTrack = false;
    for (var tr = 0; tr < MSC_TRACKS.length; tr++) {
      var track = MSC_TRACKS[tr];
      var tDone = 0;
      for (var tc = 0; tc < track.codes.length; tc++) {
        if (completedSet[track.codes[tc]]) {
          tDone += 1;
        }
      }
      if (tDone > 0) {
        shownAnyTrack = true;
        progGrid.appendChild(makeProgressCard(track.label, tDone, track.codes.length, Math.round((tDone / track.codes.length) * 100)));
      }
    }
    if (!shownAnyTrack) {
      progGrid.appendChild(makeProgressCard("M.Sc. Specialization Track (Choose A\u2013F, 6 Units)", 0, 6, 0));
    }
    container.appendChild(progGrid);

    // Verifiable Certificates Section
    container.appendChild(el("h2", null, "Issued Verifiable Certificates (" + certs.length + ")"));
    if (certs.length === 0) {
      container.appendChild(
        el(
          "div",
          { className: "chu-empty-state" },
          "Pass both the Graded Exam (>=70%) and the Signature Lab Assignment for any course to automatically receive your Ed25519-signed Certificate of Completion."
        )
      );
    } else {
      var cGrid = el("div", { className: "chu-cert-grid" });
      for (var j = 0; j < certs.length; j++) {
        var cert = certs[j];
        var card = el("div", { className: "chu-cert-mini" });
        var badgeRow = el("div", { className: "chu-course-banner__eyebrow" });
        badgeRow.appendChild(el("span", { className: "chu-badge chu-badge--amber" }, cert.kind || "course"));
        if (cert.code) {
          badgeRow.appendChild(el("span", { className: "chu-badge chu-badge--teal" }, cert.code));
        }
        card.appendChild(badgeRow);
        card.appendChild(el("strong", null, cert.title || cert.code || cert.certificate_id));
        if (cert.issued_at) {
          card.appendChild(el("div", { className: "chu-mono" }, "Issued: " + String(cert.issued_at).slice(0, 10)));
        }
        var cActs = el("div", { className: "chu-cert-mini__actions" });
        cActs.appendChild(
          el(
            "a",
            {
              href: "../verify/?id=" + encodeURIComponent(cert.certificate_id),
              className: "chu-btn chu-btn--primary",
            },
            "Verify & Print PDF"
          )
        );
        if (cert.svg_path || (cert.certificate_id && /^[A-Za-z0-9._-]{3,128}$/.test(String(cert.certificate_id)))) {
          var svgRel = cert.svg_path ? String(cert.svg_path).replace(/^\/+/, "") : "certificates/" + cert.certificate_id + ".svg";
          cActs.appendChild(
            el(
              "a",
              {
                href: RAW_BASE + svgRel,
                target: "_blank",
                rel: "noopener noreferrer",
                className: "chu-btn chu-btn--ghost",
              },
              "SVG"
            )
          );
        }
        card.appendChild(cActs);
        cGrid.appendChild(card);
      }
      container.appendChild(cGrid);
    }

    // Course-by-Course Activity Table
    container.appendChild(el("h2", null, "Recorded Course Activity (" + courseKeys.length + ")"));
    if (courseKeys.length === 0) {
      container.appendChild(el("div", { className: "chu-empty-state" }, "No individual course attempts recorded yet."));
    } else {
      var tbl = el("table", null);
      var thead = el("thead", null);
      var htr = el("tr", null);
      var cols = ["Course", "Title", "Exam", "Assignment", "Status", "Certificate"];
      for (var cIdx = 0; cIdx < cols.length; cIdx++) {
        htr.appendChild(el("th", null, cols[cIdx]));
      }
      thead.appendChild(htr);
      tbl.appendChild(thead);

      var tbody = el("tbody", null);
      for (var rIdx = 0; rIdx < courseKeys.length; rIdx++) {
        var code = courseKeys[rIdx];
        var item = coursesMap[code] || {};
        var trEl = el("tr", null);

        var tdCode = el("td", { className: "chu-mono" });
        tdCode.appendChild(el("a", { href: "../courses/" + encodeURIComponent(code.toLowerCase()) + "/" }, code));
        trEl.appendChild(tdCode);

        trEl.appendChild(el("td", null, item.course_title || "\u2014"));

        var examText = item.exam_passed
          ? "Passed (" + (item.best_score_pct !== undefined ? item.best_score_pct + "%" : "\u2713") + ")"
          : item.best_score_pct !== undefined
          ? "Best " + item.best_score_pct + "%"
          : "Pending";
        trEl.appendChild(el("td", null, examText));

        trEl.appendChild(el("td", null, item.assignment_accepted ? "Accepted" : "Pending"));

        var tdStatus = el("td", null);
        tdStatus.appendChild(
          el(
            "span",
            { className: "chu-badge " + (item.completed ? "chu-badge--valid" : "chu-badge--slate") },
            item.completed ? "Completed" : "In Progress"
          )
        );
        trEl.appendChild(tdStatus);

        var tdCert = el("td", null);
        if (item.certificate_id) {
          tdCert.appendChild(
            el("a", { href: "../verify/?id=" + encodeURIComponent(item.certificate_id) }, "Verify")
          );
        } else {
          tdCert.textContent = "\u2014";
        }
        trEl.appendChild(tdCert);
        tbody.appendChild(trEl);
      }
      tbl.appendChild(tbody);
      container.appendChild(tbl);
    }
  }

  function makeProgressCard(label, done, total, pct) {
    var card = el("div", { className: "chu-progress-card" });
    var head = el("div", { className: "chu-progress-card__head" });
    head.appendChild(el("span", null, label));
    head.appendChild(el("span", { className: "chu-mono" }, done + "/" + total + " (" + pct + "%)"));
    card.appendChild(head);

    var bar = el("div", {
      className: "chu-progress-bar",
      role: "progressbar",
      "aria-valuenow": String(pct),
      "aria-valuemin": "0",
      "aria-valuemax": "100",
    });
    var fill = el("div", { className: "chu-progress-bar__fill" });
    fill.style.width = pct + "%";
    bar.appendChild(fill);
    card.appendChild(bar);
    return card;
  }

  // =========================================================================
  // 3. Home Page Progressive Enhancements (Hero Reduced-Motion + Open Campus Flow)
  // =========================================================================
  function initHomeEnhancements() {
    var video = document.getElementById("chu-hero-video");
    var toggleBtn = document.getElementById("chu-hero-motion-toggle");
    if (video && video.getAttribute("data-bound") !== "true") {
      video.setAttribute("data-bound", "true");
      var mq = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");

      function applyMotionPreference() {
        if (mq && mq.matches) {
          video.pause();
          video.removeAttribute("autoplay");
        }
      }
      applyMotionPreference();
      if (mq && typeof mq.addEventListener === "function") {
        mq.addEventListener("change", applyMotionPreference);
      }

      if (toggleBtn) {
        toggleBtn.addEventListener("click", function () {
          if (video.paused) {
            video.play().catch(function () {});
            toggleBtn.textContent = "Pause Ambient Film";
            toggleBtn.setAttribute("aria-pressed", "false");
          } else {
            video.pause();
            toggleBtn.textContent = "Play Ambient Film";
            toggleBtn.setAttribute("aria-pressed", "true");
          }
        });
      }
    }

    var flowRoot = document.getElementById("chu-campus-explainer");
    if (flowRoot && flowRoot.getAttribute("data-bound") !== "true") {
      flowRoot.setAttribute("data-bound", "true");
      var steps = flowRoot.querySelectorAll(".chu-campus-step");
      var detailText = document.getElementById("chu-campus-step-detail");
      var detailCta = document.getElementById("chu-campus-step-cta");

      for (var i = 0; i < steps.length; i++) {
        (function (stepBtn) {
          stepBtn.addEventListener("click", function () {
            for (var j = 0; j < steps.length; j++) {
              steps[j].classList.remove("is-active");
              steps[j].setAttribute("aria-selected", "false");
            }
            stepBtn.classList.add("is-active");
            stepBtn.setAttribute("aria-selected", "true");
            if (detailText) {
              detailText.textContent = stepBtn.getAttribute("data-detail") || "";
            }
            if (detailCta) {
              var href = stepBtn.getAttribute("data-href");
              var ctaLabel = stepBtn.getAttribute("data-cta");
              if (href && isSafeUrl(href)) {
                detailCta.setAttribute("href", href);
              }
              if (ctaLabel) {
                detailCta.textContent = ctaLabel;
              }
            }
          });
        })(steps[i]);
      }
    }
  }

  function bootAll() {
    initCourseCampus();
    initDashboardApp();
    initHomeEnhancements();
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", bootAll);
    } else {
      bootAll();
    }
    if (typeof window !== "undefined" && window.document$ && typeof window.document$.subscribe === "function") {
      window.document$.subscribe(bootAll);
    }
  }
})();
