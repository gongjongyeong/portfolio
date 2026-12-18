// 입력한 디자인 설정을 CSS 변수에 적용합니다.
document.addEventListener('DOMContentLoaded', function () {
  const headingColor = document.getElementById('heading-color');
  const textColor = document.getElementById('text-color');
  const backgroundColor = document.getElementById('background-color');
  const fontSize = document.getElementById('font-size');
  const textAlign = document.getElementById('text-align');
  const fontFamily = document.getElementById('font-family');
  const resetButton = document.getElementById('reset-design');
  const message = document.getElementById('design-message');

  // 디자인 설정이 없는 페이지에서는 기능을 실행하지 않습니다.
  if (!headingColor || !textColor || !backgroundColor || !fontSize || !textAlign || !fontFamily || !resetButton || !message) return;

  const body = document.body;
  const original = {
    heading: '#234f68', text: '#222222', background: '#eeeeee',
    header: '#acd8e5', menu: '#858585', fontSize: '16px',
    textAlign: 'left', fontFamily: "Arial, 'Malgun Gothic', sans-serif"
  };

  const themes = {
    blue: { heading: '#234f68', text: '#222222', background: '#eeeeee', header: '#acd8e5', menu: '#858585' },
    gray: { heading: '#3d4a53', text: '#262626', background: '#e5e8ea', header: '#c7d0d5', menu: '#70777b' },
    cream: { heading: '#76543a', text: '#43382e', background: '#f5efe5', header: '#e8d7bd', menu: '#897866' }
  };

  let currentTheme = themes.blue;

  // 앞에서 선택한 디자인을 입력창에도 표시합니다.
  try {
    const saved = JSON.parse(sessionStorage.getItem('studentPageDesign') || 'null');
    if (saved) {
      headingColor.value = saved.heading || original.heading;
      textColor.value = saved.text || original.text;
      backgroundColor.value = saved.background || original.background;
      fontSize.value = saved.fontSize || original.fontSize;
      textAlign.value = saved.textAlign || original.textAlign;
      fontFamily.value = saved.fontFamily || original.fontFamily;
      currentTheme = {
        header: saved.header || original.header,
        menu: saved.menu || original.menu
      };
      document.querySelectorAll('[data-theme]').forEach(function (button) {
        button.classList.toggle('active',
          themes[button.dataset.theme] &&
          themes[button.dataset.theme].header === currentTheme.header &&
          themes[button.dataset.theme].menu === currentTheme.menu
        );
      });
    }
  } catch (error) {
    // 저장된 설정이 없으면 기본 디자인을 사용합니다.
  }

  function saveDesign() {
    const design = {
      heading: headingColor.value,
      text: textColor.value,
      background: backgroundColor.value,
      siteBackground: backgroundColor.value === original.background ? '#ffffff' : backgroundColor.value,
      header: currentTheme.header,
      menu: currentTheme.menu,
      fontSize: fontSize.value,
      textAlign: textAlign.value,
      fontFamily: fontFamily.value
    };
    try { sessionStorage.setItem('studentPageDesign', JSON.stringify(design)); } catch (error) { /* 저장이 막혀도 현재 페이지 디자인은 적용합니다. */ }
  }

  function applyDesign() {
    body.style.setProperty('--heading-color', headingColor.value);
    body.style.setProperty('--text-color', textColor.value);
    body.style.setProperty('--page-background', backgroundColor.value);
    body.style.setProperty('--site-background', backgroundColor.value === original.background ? '#ffffff' : backgroundColor.value);
    body.style.setProperty('--header-color', currentTheme.header);
    body.style.setProperty('--menu-color', currentTheme.menu);
    body.style.setProperty('--body-font-size', fontSize.value);
    body.style.setProperty('--body-font-family', fontFamily.value);
    body.style.setProperty('--content-align', textAlign.value);
    saveDesign();
    message.textContent = '선택한 디자인을 페이지에 적용했습니다.';
  }

  [headingColor, textColor, backgroundColor, fontSize, textAlign, fontFamily].forEach(function (control) {
    control.addEventListener('input', applyDesign);
    control.addEventListener('change', applyDesign);
  });

  document.querySelectorAll('[data-theme]').forEach(function (button) {
    button.addEventListener('click', function () {
      const selectedTheme = themes[button.dataset.theme];
      if (!selectedTheme) return;
      currentTheme = selectedTheme;
      headingColor.value = selectedTheme.heading;
      textColor.value = selectedTheme.text;
      backgroundColor.value = selectedTheme.background;
      document.querySelectorAll('[data-theme]').forEach(function (item) { item.classList.remove('active'); });
      button.classList.add('active');
      applyDesign();
    });
  });

  resetButton.addEventListener('click', function () {
    headingColor.value = original.heading;
    textColor.value = original.text;
    backgroundColor.value = original.background;
    fontSize.value = original.fontSize;
    textAlign.value = original.textAlign;
    fontFamily.value = original.fontFamily;
    currentTheme = themes.blue;
    document.querySelectorAll('[data-theme]').forEach(function (item) {
      item.classList.toggle('active', item.dataset.theme === 'blue');
    });
    applyDesign();
    message.textContent = '처음 디자인으로 돌아왔습니다.';
  });
});
