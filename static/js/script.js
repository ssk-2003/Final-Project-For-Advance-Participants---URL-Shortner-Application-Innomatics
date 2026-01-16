function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        const toastEl = document.getElementById('copyToast');
        const toast = new bootstrap.Toast(toastEl);
        toast.show();
    }).catch(err => {
        console.error('Failed to copy: ', err);
    });
}
