// 현재 열려 있는 HTML 파일에 맞춰 위쪽 메뉴를 표시합니다.
document.addEventListener('DOMContentLoaded', function () {
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  const menuLinks = document.querySelectorAll('.main-nav a[data-page]');

  menuLinks.forEach(function (link) {
    const isCurrentPage = link.dataset.page === currentPage;
    link.classList.toggle('active', isCurrentPage);
    if (isCurrentPage) {
      link.setAttribute('aria-current', 'page');
    } else {
      link.removeAttribute('aria-current');
    }
  });
});
