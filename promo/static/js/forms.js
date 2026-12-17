const form = document.querySelector("#contact-form");

const CUSTOM_MESSAGES = {
  email: "Please enter a valid email address.",
  tel: "Please enter a valid phone number.",
  text: "Please enter a value between 3 and 20 characters.",
  textarea: "Please enter a message before sending."
};

function getFieldKind(field) {
  if (field.tagName === "TEXTAREA") return "textarea";
  return field.type;
}

function getErrorElement(field) {
    if(field.parentElement.querySelector(".field-error")) {
        return field.parentElement.querySelector(".field-error")
    }
  return  null;
}

function validateField(field, showMessage = false) {
  field.setCustomValidity("");

  const trimmed = field.value.trim();
  if (field.required && trimmed.length === 0) {
    field.setCustomValidity(CUSTOM_MESSAGES[getFieldKind(field)] || "This field is required.");
  }

  const isValid = field.checkValidity();
  const errorEl = getErrorElement(field);

  if (errorEl) {
    if (isValid) {
      errorEl.textContent = "";
    } else if (showMessage) {
      errorEl.textContent =
        field.validationMessage || CUSTOM_MESSAGES[getFieldKind(field)] || "Invalid value.";
    }
  }

  return isValid;
}

function syncSubmitButton(fields, submitBtn) {
  if (!submitBtn) return;
  const allValid = [...fields].every((field) => validateField(field, false));
  submitBtn.disabled = !allValid;
}

if (form) {
  const fields = form.querySelectorAll("input, textarea, select");
  const submitBtn = form.querySelector('button[type="submit"]');
  const spinner = document.querySelector(".submit-spinner");

  fields.forEach((field) => {
    // Handles typing and many autofill paths
    field.addEventListener("input", () => {
      syncSubmitButton(fields, submitBtn);
    });

    // Handles autofill/selection changes and shows errors once a field is left
    field.addEventListener("change", () => {
      validateField(field, true);
      syncSubmitButton(fields, submitBtn);
    });

    field.addEventListener("blur", () => {
      field.value = field.value.trim();
      validateField(field, true);
      syncSubmitButton(fields, submitBtn);
    });
  });

  // Initial check in case the browser pre-filled or restored values on load
  window.addEventListener("DOMContentLoaded", () => {
    syncSubmitButton(fields, submitBtn);
  });

  form.addEventListener("submit", (e) => {
    let formValid = true;
    fields.forEach((field) => {
      field.value = field.value.trim();
      if (!validateField(field, true)) {
        formValid = false;
      }
    });

    if (!formValid) {
      e.preventDefault();
      syncSubmitButton(fields, submitBtn);
      const firstInvalid = [...fields].find((f) => !f.checkValidity());
      firstInvalid.focus();
      return;
    }

    if (submitBtn) submitBtn.disabled = true;
    fields.forEach((field) => field.classList.add("is-submitting"));

    if (spinner) {
      spinner.removeAttribute("hidden");
      spinner.classList.add("spin");
    }
  });
}
