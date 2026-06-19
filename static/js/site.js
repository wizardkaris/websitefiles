(function () {
  const textNode = document.getElementById('typing-text');
  if (!textNode) return;

  const roles = ['Software Developer', 'Tech Geek', 'Computer Repair Technician', 'System Administrator'];
  let roleIndex = 0;
  let charIndex = 0;
  let deleting = false;

  function tick() {
    const role = roles[roleIndex];
    textNode.textContent = deleting ? role.slice(0, charIndex--) : role.slice(0, charIndex++);

    if (!deleting && charIndex > role.length) {
      deleting = true;
      setTimeout(tick, 1100);
      return;
    }

    if (deleting && charIndex < 0) {
      deleting = false;
      roleIndex = (roleIndex + 1) % roles.length;
      charIndex = 0;
    }

    setTimeout(tick, deleting ? 60 : 90);
  }

  tick();
}());
