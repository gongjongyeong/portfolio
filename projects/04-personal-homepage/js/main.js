// 모든 페이지의 하단에 현재 연도를 표시합니다.
document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.current-year').forEach(function (year) {
    year.textContent = new Date().getFullYear();
  });
});
