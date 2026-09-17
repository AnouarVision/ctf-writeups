# Flappy Ozgur

**Competition:** StarHackademINT 2026 <br>
**Category:** Web

<img src="challenge.png">

---

## Solution

The challenge is a small game in the style of **Flappy Bird**. By analyzing the `game.js` file, I can reconstruct how the system works and understand how the score is determined.

```javascript
const game = document.getElementById("game");
const player = document.getElementById("player");
const score_display = document.getElementById("score");

let gameRunning = false;

let birdY = 250;
let velocity = 0;

let gravity = 0.5;
let jump = -8;

let pipes = [];
let pipeIndex = 0;

let pipeTimeout;
let pipeVelocity = 2;
let pipeAcceleration = .005; // Acceleration per frame

let score = 0;

let passedPipes = [];
let hasSubmitted = false;

const heights = ["low","mid","high","mid"];
const heightValues = {
    low: 400,
    mid: 250,
    high: 100
};

document.addEventListener("keydown", () => {
    if(!gameRunning) return;
    velocity = jump;
});

function createPipe(){
    const heightType = heights[pipeIndex % heights.length];
    const topHeight = heightValues[heightType];

    pipeIndex++;

    const gap = 150;

    const topPipe = document.createElement("div");
    topPipe.className = "pipe";
    topPipe.style.height = topHeight + "px";
    topPipe.style.left = "400px";
    topPipe.style.top = "0px";

    const bottomPipe = document.createElement("div");
    bottomPipe.className = "pipe";
    bottomPipe.style.height = (600 - topHeight - gap) + "px";
    bottomPipe.style.left = "400px";
    bottomPipe.style.bottom = "0px";

    game.appendChild(topPipe);
    game.appendChild(bottomPipe);

    pipes.push({
        x:400,
        top:topPipe,
        bottom:bottomPipe,
        heightType,
        passed:false
    });
}

function update(){
    if (!gameRunning) return;

    velocity += gravity;
    birdY += velocity;

    player.style.top = birdY + "px";

    if(birdY < 0 || birdY > 570){
        gameOver();
    }

    pipeVelocity += pipeAcceleration

    pipes.forEach(pipe=>{
        // Movement
        pipe.x -= pipeVelocity;

        pipe.top.style.left = pipe.x + "px";
        pipe.bottom.style.left = pipe.x + "px";

        // Score detection
        if(!pipe.passed && pipe.x < 80){
            pipe.passed = true;
            score++;

            score_display.innerText = score;

            passedPipes.push({
                height:pipe.heightType
            });
        }

        // Cleanup
        if(pipe.x < -60){
            pipe.top.remove();
            pipe.bottom.remove();
        }

        // Collisions
        const birdRect = player.getBoundingClientRect();
        const topRect = pipe.top.getBoundingClientRect();
        const bottomRect = pipe.bottom.getBoundingClientRect();

        if(
            birdRect.left < topRect.right &&
            birdRect.right > topRect.left &&
            birdRect.top < topRect.bottom
        ){
            gameOver();
        }

        if(
            birdRect.left < bottomRect.right &&
            birdRect.right > bottomRect.left &&
            birdRect.bottom > bottomRect.top
        ){
            gameOver();
        }

    });

}

function schedulePipe(){
    if(!gameRunning) return;

    createPipe();

    let delay = 3000;
    delay = Math.max(700, delay - pipeVelocity * 300);

    pipeTimeout = setTimeout(schedulePipe, delay);
}

let gameLoop;
let pipeLoop;

function startGame(){
    if(gameRunning) return;

    document.getElementById("gameOverModal").classList.add("hidden");

    resetGame();

    gameRunning = true;

    gameLoop = setInterval(update, 20);
    schedulePipe();
}

function stopGame(){
    gameRunning = false;

    clearInterval(gameLoop);
    clearTimeout(pipeTimeout);
}

function resetGame(){
    birdY = 250;
    velocity = 0;
    score = 0;
    pipeVelocity = 2;
    pipeIndex = 0;
    hasSubmitted = false;

    passedPipes = [];

    score_display.innerText = 0;

    pipes.forEach(p=>{
        p.top.remove();
        p.bottom.remove();
    });

    pipes = [];

    player.style.top = birdY + "px";
}

function gameOver(){
    if(!gameRunning) return;

    stopGame();

    document.getElementById("gameOverModal").classList.remove("hidden");
}

function loadLeaderboard() {
    fetch("/api/leaderboard")
        .then(r => r.json())
        .then(data => {
            const board = document.getElementById("leaderboard");
            board.innerHTML = "";

            const header = document.createElement("tr");
            header.innerHTML = "<th>Username</th><th>Score</th>";
            board.appendChild(header);

            data.forEach(x => {
                const tr = document.createElement("tr");

                const name = document.createElement("td");
                name.textContent = x.name;

                const score = document.createElement("td");
                score.textContent = x.score;

                tr.appendChild(name);
                tr.appendChild(score);

                board.appendChild(tr);
            });
        });
}

loadLeaderboard();

document.getElementById("start").onclick = () => {
    document.getElementById("startModal").classList.add("hidden");
    startGame();
};

document.getElementById("submitScore").onclick = () => {
    if (hasSubmitted) return;
    hasSubmitted = true;

    const name = document.getElementById("playerName").value || "HRTC";

    fetch("/api/submit",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            name,
            score,
            pipes:passedPipes
        })
    }).then(() => {
        loadLeaderboard();
    });

};
```

The client sends a `POST` request to `/api/submit` containing a JSON payload with three fields:

- `name`: the player's name;
- `score`: the score obtained;
- `pipes`: the list of pipes passed.

The interesting part of the code is the score handling:

```javascript
if(!pipe.passed && pipe.x < 80){
    pipe.passed = true;
    score++;

    score_display.innerText = score;

    passedPipes.push({ height: pipe.heightType });
}
```

Each time a pipe is passed, the `score` variable is incremented by one and the pipe's characteristics are added to the `passedPipes` array.

When the player decides to submit the score, the client therefore sends a request like this:

```javascript
fetch("/api/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" }, body: JSON.stringify({
        name, score, pipes: passedPipes
    })
});
```

The score and pipes are determined entirely by the client and sent directly to the server.

It is therefore not necessary to actually play until reaching 100 points, as long as the backend does not verify that the `score` value actually matches the pipes sent or that the score was obtained through a normal game.

We can therefore manually craft a POST request, setting directly:

score = 100

and providing an array of pipes consistent with the expected format.

To generate 100 pipes quickly, we can use the pattern already present in the game:

["low", "mid", "high", "mid"]

which gives:

```javascript
(() => {
    const myPipes = [];

    for (let i = 0; i < 100; i++) {
        myPipes.push({
            height: heights[i % heights.length]
        });
    }

    fetch('/api/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            name: 'bot',
            score: 100,
            pipes: myPipes
        })
    })
    .then(r => r.json())
    .then(console.log);
})();
```

This bypasses the normal gameplay entirely; instead of actually getting 100 points by passing pipes, I directly send the backend a payload that declares that score.

The server accepts the value and returns the flag:

<img src="flag.png">

---

## Flag

```
Star{V1ct0ry_r0y473!}
```