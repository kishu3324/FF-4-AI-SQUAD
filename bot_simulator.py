
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FF AI SQUAD</title>
<style>
* { box-sizing:border-box; }
body {
  margin:0;
  padding:20px;
  background:#090d16;
  color:white;
  font-family:Arial,sans-serif;
  text-align:center;
}
h1 { color:#ff642e; }
.subtitle { color:#9ba8bb; }
.player {
  background:#172235;
  border:1px solid #35435a;
  border-radius:14px;
  padding:18px;
  margin:12px 0;
}
.status { color:#36e68a; }
.points { color:#ff9b45; }
button {
  border:0;
  border-radius:10px;
  padding:14px 22px;
  margin:7px;
  font-size:16px;
  font-weight:bold;
  color:white;
  background:#ff5722;
}
#stop { background:#475569; }
.total {
  color:#ffad55;
  font-size:25px;
}
</style>
</head>
<body>

<h1>🔥 FF AI SQUAD</h1>
<p class="subtitle">4 PLAYER GLORY SIMULATOR</p>

<div id="players"></div>

<h2 class="total" id="total">Total Glory: 0</h2>
<p id="message">Squad Offline</p>

<button onclick="start()">▶ START MATCH</button>
<button id="stop" onclick="stop()">■ STOP</button>

<script>
let glory = [0,0,0,0];
let running = false;
let timer = null;

function show() {
  document.getElementById("players").innerHTML =
    glory.map((g,i) => `
      <div class="player">
        <h2>🤖 AI Player ${i+1}</h2>
        <p class="status">${running ? "● ONLINE" : "● OFFLINE"}</p>
        <h3 class="points">${g} Glory</h3>
      </div>
    `).join("");

  document.getElementById("total").innerText =
    "Total Glory: " + glory.reduce((a,b)=>a+b,0);
}

function start() {
  if (running) return;
  running = true;
  document.getElementById("message").innerText =
    "🔥 Simulation Running";

  show();

  timer = setInterval(() => {
    glory = glory.map(g => g + Math.floor(Math.random()*10)+1);
    show();
  }, 2000);
}

function stop() {
  running = false;
  clearInterval(timer);
  document.getElementById("message").innerText =
    "Squad Offline";
  show();
}

show();
</script>

</body>
</html>
