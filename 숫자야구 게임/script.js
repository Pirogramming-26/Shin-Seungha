const MAX_ATTEMPTS = 9;
let answer = [];
let attempts = MAX_ATTEMPTS;

const inputs = document.querySelectorAll(".input-field");
const submitBtn = document.querySelector(".submit-button");
const resultImg = document.getElementById("game-result-img");
const attemptsEl = document.getElementById("attempts");
const resultsEl = document.getElementById("results");

function makeAnswer() {
    const numbers = [];
    while (numbers.length < 3) {
        const n = Math.floor(Math.random() * 10);
        if (!numbers.includes(n)) {
            numbers.push(n);
        }
    }
    return numbers;
}

function clearInputs() {
    inputs.forEach((input) => {
        input.value = "";
    });
    inputs[0].focus();
}

function init() {
    attempts = MAX_ATTEMPTS;
    answer = makeAnswer();
    attemptsEl.textContent = attempts;
    resultsEl.innerHTML = "";
    resultsEl.style.width = "100%";
    resultImg.src = "";
    submitBtn.disabled = false;
    clearInputs();
}

function getScore(guess) {
    let strike = 0;
    let ball = 0;

    guess.forEach((num, i) => {
        if (num === answer[i]) {
            strike++;
        } else if (answer.includes(num)) {
            ball++;
        }
    });

    return { strike, ball };
}

function addResultLine(guess, strike, ball) {
    let rightHTML;

    if (strike === 0 && ball === 0) {
        rightHTML = `<span class="num-result out">O</span>`;
    } else {
        rightHTML = `${strike} <span class="num-result strike">S</span> ${ball} <span class="num-result ball">B</span>`;
    }

    resultsEl.innerHTML += `
        <div class="check-result" style="justify-content: space-between;">
            <div class="left">${guess.join(" ")}</div>
            <div>:</div>
            <div class="right">${rightHTML}</div>
        </div>
    `;
}

function endGame(isWin) {
    resultImg.src = isWin ? "success.png" : "fail.png";
    submitBtn.disabled = true;
}

function check_numbers() {
    let isEmpty = false;
    inputs.forEach((input) => {
        if (input.value.trim() === "") {
            isEmpty = true;
        }
    });
    if (isEmpty) {
        clearInputs();
        return;
    }

    const guess = [];
    inputs.forEach((input) => {
        guess.push(Number(input.value));
    });

    const { strike, ball } = getScore(guess);

    attempts--;
    attemptsEl.textContent = attempts;

    addResultLine(guess, strike, ball);
    clearInputs();

    if (strike === 3) {
        endGame(true);
    } else if (attempts === 0) {
        endGame(false);
    }
}

init();