const board = document.querySelector('#board');
const statusLabel = document.querySelector('#status');
const turnMark = document.querySelector('#turn-mark');
const errorMessage = document.querySelector('#error');
const newGameButton = document.querySelector('#new-game');
const winningLines = [
  [0, 1, 2], [3, 4, 5], [6, 7, 8],
  [0, 3, 6], [1, 4, 7], [2, 5, 8],
  [0, 4, 8], [2, 4, 6],
];

let game = null;
let pending = false;

const cells = Array.from({ length: 9 }, (_, index) => {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'cell';
  button.addEventListener('click', () => play(index));
  board.append(button);
  return button;
});

function render() {
  const marks = game?.board.flat() ?? Array(9).fill('');
  const winningCells = new Set(
    game?.status === 'won'
      ? winningLines.filter((line) => line.every((index) => marks[index] === game.winner)).flat()
      : [],
  );
  const currentMark = game?.winner ?? game?.next_mark;
  turnMark.textContent = currentMark ?? '';
  turnMark.classList.toggle('mark-x', currentMark === 'X');
  turnMark.classList.toggle('mark-o', currentMark === 'O');

  if (!game) {
    statusLabel.textContent = pending ? 'Загружаем партию…' : 'Партия не началась';
  } else if (game.status === 'won') {
    statusLabel.textContent = `Победил ${game.winner}`;
  } else if (game.status === 'draw') {
    statusLabel.textContent = 'Ничья';
  } else {
    statusLabel.textContent = `Ход ${game.next_mark}`;
  }

  cells.forEach((cell, index) => {
    const mark = marks[index];
    const row = Math.floor(index / 3) + 1;
    const col = index % 3 + 1;
    cell.textContent = mark;
    cell.setAttribute('aria-label', `Строка ${row}, столбец ${col}: ${mark || 'пусто'}`);
    cell.setAttribute('aria-disabled', String(pending || game?.status !== 'in_progress' || Boolean(mark)));
    cell.classList.toggle('mark-x', mark === 'X');
    cell.classList.toggle('mark-o', mark === 'O');
    cell.classList.toggle('winning', winningCells.has(index));
  });
  newGameButton.disabled = pending;
}

async function updateGame(path, payload) {
  pending = true;
  errorMessage.hidden = true;
  render();

  try {
    const options = { method: 'POST' };
    if (payload) {
      options.headers = { 'Content-Type': 'application/json' };
      options.body = JSON.stringify(payload);
    }

    const response = await fetch(path, options);
    if (!response.ok) {
      const error = await response.json().catch(() => null);
      errorMessage.textContent = typeof error?.detail === 'string'
        ? error.detail
        : 'Не удалось выполнить запрос. Попробуйте ещё раз.';
      errorMessage.hidden = false;
      return;
    }
    game = await response.json();
  } catch {
    errorMessage.textContent = 'Сервер недоступен. Попробуйте ещё раз.';
    errorMessage.hidden = false;
  } finally {
    pending = false;
    render();
  }
}

function play(index) {
  if (cells[index].getAttribute('aria-disabled') === 'true') return;

  updateGame(`/games/${game.id}/moves`, {
    row: Math.floor(index / 3),
    col: index % 3,
  });
}

newGameButton.addEventListener('click', () => updateGame('/games'));
updateGame('/games');
