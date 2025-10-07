const uploadBtn = document.getElementById('uploadBtn');
const resumeInput = document.getElementById('resumeInput');
const loading = document.getElementById('loading');
const matchScoreDiv = document.getElementById('matchScore');
const strengthsList = document.querySelector('.strengths ul');
const improvementsList = document.querySelector('.improvements ul');

uploadBtn.addEventListener('click', () => {
    const file = resumeInput.files[0];
    if(!file) return alert('Please select a file');
    const formData = new FormData();
    formData.append('resume', file);

    loading.style.display = 'block';

    fetch('/upload_resume', { method:'POST', body:formData })
    .then(res => res.json())
    .then(data => {
        loading.style.display = 'none';
        matchScoreDiv.innerHTML = `<h3>Match Score: ${data.match_score}%</h3>`;
        strengthsList.innerHTML = data.strengths.map(s => `<li>${s}</li>`).join('');
        improvementsList.innerHTML = data.improvements.map(s => `<li>${s}</li>`).join('');
    })
    .catch(err => {
        loading.style.display='none';
        alert('Error uploading resume');
    });
});

// Theme toggle
document.getElementById('theme-toggle').addEventListener('click', () => {
    document.body.classList.toggle('light-mode');
});
