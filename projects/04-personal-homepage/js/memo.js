// 메모를 등록하고 색상과 글자 크기를 적용합니다.
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('memo-form');
  const input = document.getElementById('memo-input');
  const colorInput = document.getElementById('memo-color');
  const sizeInput = document.getElementById('memo-size');
  const list = document.getElementById('memo-list');
  const message = document.getElementById('memo-message');
  const clearButton = document.getElementById('clear-memos');

  // 메모장이 없는 페이지에서는 실행하지 않습니다.
  if (!form || !input || !colorInput || !sizeInput || !list || !message || !clearButton) return;

  const storageKey = 'studentPageMemos';
  let memos = [];
  try {
    memos = JSON.parse(sessionStorage.getItem(storageKey) || '[]');
    if (!Array.isArray(memos)) memos = [];
  } catch (error) {
    memos = [];
  }

  function saveMemos() {
    try {
      sessionStorage.setItem(storageKey, JSON.stringify(memos));
    } catch (error) {
      message.textContent = '브라우저 저장 기능을 사용할 수 없어 현재 페이지에서만 메모가 유지됩니다.';
    }
  }

  function showMemos() {
    list.innerHTML = '';
    if (memos.length === 0) {
      const empty = document.createElement('li');
      empty.className = 'empty-message';
      empty.textContent = '아직 작성한 메모가 없습니다.';
      list.appendChild(empty);
      return;
    }

    memos.forEach(function (memo, index) {
      const item = document.createElement('li');
      item.className = 'memo-item';
      const text = document.createElement('span');
      text.className = 'memo-item-text';
      text.textContent = memo.text;
      text.style.color = memo.color;
      text.style.fontSize = memo.size + 'px';

      const deleteButton = document.createElement('button');
      deleteButton.type = 'button';
      deleteButton.className = 'memo-delete';
      deleteButton.textContent = '삭제';
      deleteButton.addEventListener('click', function () {
        memos.splice(index, 1);
        saveMemos();
        showMemos();
        message.textContent = '메모를 삭제했습니다.';
      });
      item.append(text, deleteButton);
      list.appendChild(item);
    });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    const value = input.value.trim();
    if (value === '') {
      message.textContent = '메모 내용을 입력해 주세요.';
      return;
    }
    memos.push({ text: value, color: colorInput.value, size: Number(sizeInput.value) });
    saveMemos();
    input.value = '';
    showMemos();
    message.textContent = '메모를 등록했습니다.';
    input.focus();
  });

  clearButton.addEventListener('click', function () {
    memos = [];
    saveMemos();
    showMemos();
    message.textContent = '메모를 모두 삭제했습니다.';
  });

  showMemos();
});
