// 캔버스에 공과 패들을 그려 간단한 핑퐁 게임을 실행합니다.
document.addEventListener('DOMContentLoaded', function () {
  const canvas = document.getElementById('pong-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const scoreText = document.getElementById('score');
  const livesText = document.getElementById('lives');
  const startButton = document.getElementById('start-game');
  const pauseButton = document.getElementById('pause-game');
  const resetButton = document.getElementById('reset-game');
  const messageBox = document.getElementById('game-message');
  const messageTitle = document.getElementById('game-message-title');
  const messageText = document.getElementById('game-message-text');

  const width = canvas.width;
  const height = canvas.height;
  const paddle = { width: 112, height: 12, x: (width - 112) / 2, y: height - 28 };
  let ball = { x: width / 2, y: height / 2, radius: 8, vx: 3.2, vy: 3.8 };
  let score = 0;
  let lives = 3;
  let running = false;
  let paused = false;
  let animationId = null;
  const keys = { left: false, right: false };

  function updateNumbers() {
    scoreText.textContent = score;
    livesText.textContent = lives;
  }

  function showMessage(title, text) {
    messageTitle.textContent = title;
    messageText.textContent = text;
    messageBox.classList.remove('hidden');
  }

  function hideMessage() { messageBox.classList.add('hidden'); }

  function resetBall() {
    const direction = Math.random() < 0.5 ? -1 : 1;
    ball = { x: width / 2, y: height / 2, radius: 8, vx: 3.2 * direction, vy: 3.8 };
  }

  function draw() {
    ctx.clearRect(0, 0, width, height);
    ctx.fillStyle = '#f2f6f8';
    ctx.fillRect(0, 0, width, height);
    ctx.strokeStyle = '#d0dce2';
    ctx.setLineDash([6, 7]);
    ctx.beginPath();
    ctx.moveTo(0, height - 49);
    ctx.lineTo(width, height - 49);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = '#315f7a';
    ctx.fillRect(paddle.x, paddle.y, paddle.width, paddle.height);
    ctx.fillStyle = '#d17a45';
    ctx.beginPath();
    ctx.arc(ball.x, ball.y, ball.radius, 0, Math.PI * 2);
    ctx.fill();
  }

  function stopLoop() {
    if (animationId !== null) cancelAnimationFrame(animationId);
    animationId = null;
  }

  function finishGame() {
    running = false;
    paused = false;
    stopLoop();
    pauseButton.disabled = true;
    pauseButton.textContent = '일시정지';
    showMessage('게임 종료', '최종 점수는 ' + score + '점입니다. 다시하기를 눌러주세요.');
    draw();
  }

  function movePaddle(event) {
    const rect = canvas.getBoundingClientRect();
    const scaleX = width / rect.width;
    const pointerX = (event.clientX - rect.left) * scaleX;
    paddle.x = Math.max(0, Math.min(width - paddle.width, pointerX - paddle.width / 2));
    if (!running) draw();
  }

  canvas.addEventListener('pointermove', movePaddle);
  canvas.addEventListener('pointerdown', movePaddle);
  canvas.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowLeft') keys.left = true;
    if (event.key === 'ArrowRight') keys.right = true;
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') event.preventDefault();
    if (event.key === 'ArrowLeft') keys.left = true;
    if (event.key === 'ArrowRight') keys.right = true;
  });
  document.addEventListener('keyup', function (event) {
    if (event.key === 'ArrowLeft') keys.left = false;
    if (event.key === 'ArrowRight') keys.right = false;
  });

  function gameLoop() {
    if (!running || paused) return;
    if (keys.left) paddle.x = Math.max(0, paddle.x - 6);
    if (keys.right) paddle.x = Math.min(width - paddle.width, paddle.x + 6);
    ball.x += ball.vx;
    ball.y += ball.vy;

    if (ball.x - ball.radius < 0 || ball.x + ball.radius > width) ball.vx *= -1;
    if (ball.y - ball.radius < 0) ball.vy = Math.abs(ball.vy);

    const hitPaddle = ball.vy > 0 &&
      ball.y + ball.radius >= paddle.y &&
      ball.y - ball.radius <= paddle.y + paddle.height &&
      ball.x >= paddle.x && ball.x <= paddle.x + paddle.width;

    if (hitPaddle) {
      const hitPoint = (ball.x - (paddle.x + paddle.width / 2)) / (paddle.width / 2);
      ball.vy = -Math.abs(ball.vy);
      ball.vx = hitPoint * 4.5;
      score += 1;
      const speed = Math.sqrt(ball.vx * ball.vx + ball.vy * ball.vy);
      const newSpeed = Math.min(7.2, 5 + score * 0.07);
      ball.vx = ball.vx / speed * newSpeed;
      ball.vy = ball.vy / speed * newSpeed;
      updateNumbers();
    }

    if (ball.y - ball.radius > height) {
      lives -= 1;
      updateNumbers();
      if (lives <= 0) { finishGame(); return; }
      resetBall();
    }

    draw();
    animationId = requestAnimationFrame(gameLoop);
  }

  function startGame() {
    if (running && paused) {
      paused = false;
      pauseButton.textContent = '일시정지';
      hideMessage();
      animationId = requestAnimationFrame(gameLoop);
      return;
    }
    if (running) return;
    if (lives <= 0) resetGame();
    running = true;
    paused = false;
    pauseButton.disabled = false;
    hideMessage();
    animationId = requestAnimationFrame(gameLoop);
  }

  function pauseGame() {
    if (!running) return;
    paused = !paused;
    if (paused) {
      stopLoop();
      pauseButton.textContent = '계속하기';
      showMessage('일시정지', '계속하기 버튼을 누르면 게임이 이어집니다.');
    } else {
      pauseButton.textContent = '일시정지';
      hideMessage();
      animationId = requestAnimationFrame(gameLoop);
    }
  }

  function resetGame() {
    stopLoop();
    score = 0;
    lives = 3;
    running = false;
    paused = false;
    paddle.x = (width - paddle.width) / 2;
    resetBall();
    updateNumbers();
    pauseButton.disabled = true;
    pauseButton.textContent = '일시정지';
    showMessage('게임 준비', '게임 시작 버튼을 눌러주세요.');
    draw();
  }

  startButton.addEventListener('click', startGame);
  pauseButton.addEventListener('click', pauseGame);
  resetButton.addEventListener('click', resetGame);
  resetGame();
});
