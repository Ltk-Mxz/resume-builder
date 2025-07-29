function addSkillField() {
  const container = document.getElementById("skills-container");
  const div = document.createElement("div");
  div.className = "skill-input";
  div.innerHTML = `
        <input type="text" class="skill-field" name="skills[]" placeholder="Une compétence" />
        <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
    `;
  container.appendChild(div);
}

function addLanguageField() {
  const container = document.getElementById("languages-container");
  const div = document.createElement("div");
  div.className = "language-input";
  div.innerHTML = `
        <input type="text" class="language-field" name="languages[]" />
        <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
    `;
  container.appendChild(div);
}

function addEducationField() {
  const container = document.getElementById("education-container");
  const div = document.createElement("div");
  div.className = "education-entry";
  div.innerHTML = `
        <div class="ed">
            <input type="text" placeholder="Diplôme" name="degrees[]" />
            <input type="text" placeholder="Établissement" name="colleges[]" />
            <input type="text" placeholder="Année" name="years[]" />
            <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
        </div>
    `;
  container.appendChild(div);
}

function addProjectField() {
  const container = document.getElementById("projects-container");
  const div = document.createElement("div");
  div.className = "project-entry";
  div.innerHTML = `
        <div class="com">
            <input type="text" placeholder="Titre du projet" name="projects[]" />
            <input type="text" placeholder="Durée" name="durations[]" />
            <input type="text" placeholder="Description" name="descriptions[]" />
            <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
        </div>
    `;
  container.appendChild(div);
}

function addExperienceField() {
  const container = document.getElementById("experience-container");
  const div = document.createElement("div");
  div.className = "experience-entry";
  div.innerHTML = `
        <div class="com">
            <input type="text" placeholder="Company Name" name="companies[]" />
            <input type="text" placeholder="Position" name="posts[]" />
            <input type="text" placeholder="Duration" name="durations[]" />
            <input type="text" placeholder="Description" name="links[]" />
            <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
        </div>
    `;
  container.appendChild(div);
}

function addAchievementField() {
  const container = document.getElementById("achievements-container");
  const div = document.createElement("div");
  div.className = "achievement-entry";
  div.innerHTML = `
        <input type="text" placeholder="Achievement" name="achievements[]" />
        <button type="button" class="remove-btn" onclick="removeField(this)"><i class="fas fa-minus"></i></button>
    `;
  container.appendChild(div);
}

function removeField(button) {
  // Recherche le conteneur le plus proche parmi les classes dynamiques
  var container = button.closest(
    '.education-entry, .skill-input, .language-input, .project-entry, .experience-entry, .achievement-entry'
  );
  if (container) {
    container.parentNode.removeChild(container);
  }
}

// Exposer les fonctions pour qu'elles soient accessibles globalement via les attributs onclick
window.addSkillField = addSkillField;
window.addLanguageField = addLanguageField;
window.addEducationField = addEducationField;
window.addProjectField = addProjectField;
window.addExperienceField = addExperienceField;
window.addAchievementField = addAchievementField;
window.removeField = removeField;
