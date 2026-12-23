document.addEventListener('DOMContentLoaded', () => {
    const openModalBtn = document.getElementById('openModal');
    const videoModal = document.getElementById('videoModal');
    const closeModalBtn = document.querySelector('.close-modal');
    const videoFrame = document.getElementById('videoFrame');

    if (openModalBtn && videoModal && videoFrame) {
        const videoSrc = videoFrame.src;

        openModalBtn.addEventListener('click', (e) => {
            e.preventDefault();
            videoModal.classList.add('active');
        });

        const closeModal = () => {
            videoModal.classList.remove('active');
            // Reset iframe src to stop the video from playing in background
            videoFrame.src = '';
            videoFrame.src = videoSrc;
        };

        if (closeModalBtn) {
            closeModalBtn.addEventListener('click', closeModal);
        }

        videoModal.addEventListener('click', (e) => {
            if (e.target === videoModal) {
                closeModal();
            }
        });

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && videoModal.classList.contains('active')) {
                closeModal();
            }
        });
    }
});
