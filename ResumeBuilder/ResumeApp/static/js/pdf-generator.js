function generatePDF(containerId) {
  const element = document.getElementById(containerId);
  const theme = element.getAttribute("data-theme");
  const color = element.getAttribute("data-color");

  const options = {
    margin: theme === "minimal" ? 0.5 : 1,
    filename: `resume-${theme}-${color}.pdf`,
    image: { type: "jpeg", quality: 0.98 },
    html2canvas: {
      scale: 2,
      useCORS: true,
      logging: true,
      windowWidth: 1200,
    },
    jsPDF: { unit: "mm", format: "a4", orientation: "portrait" },
  };

  // Ajouter les classes de thème et de couleur
  element.classList.add(`theme-${theme}`);
  element.classList.add(`color-${color}`);

  setTimeout(() => {
    html2pdf()
      .set(options)
      .from(element)
      .save()
      .then(() => {
        element.classList.remove(`theme-${theme}`);
        element.classList.remove(`color-${color}`);
      });
  }, 1000);
}
