// 다른 HTML 페이지로 이동해도 선택한 디자인이 이어지도록 설정을 저장합니다.
document.addEventListener('DOMContentLoaded', function () {
  let saved = null;
  try {
    saved = sessionStorage.getItem('studentPageDesign');
  } catch (error) {
    return;
  }
  if (!saved) return;

  try {
    const design = JSON.parse(saved);
    const root = document.body;
    root.style.setProperty('--heading-color', design.heading);
    root.style.setProperty('--text-color', design.text);
    root.style.setProperty('--page-background', design.background);
    root.style.setProperty('--site-background', design.siteBackground || '#ffffff');
    root.style.setProperty('--header-color', design.header);
    root.style.setProperty('--menu-color', design.menu);
    root.style.setProperty('--body-font-size', design.fontSize);
    root.style.setProperty('--body-font-family', design.fontFamily);
    root.style.setProperty('--content-align', design.textAlign);
  } catch (error) {
    try { sessionStorage.removeItem('studentPageDesign'); } catch (ignore) {}
  }
});
