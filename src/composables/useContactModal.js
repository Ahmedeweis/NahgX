import { ref } from 'vue';

const isOpen = ref(false);
// لما يبقى true، open() مش بتفتح المودال (الصفحة الرئيسية بتقفله مؤقتًا — شوف HomeView.vue)
const isLocked = ref(false);
let onBlocked = null; // بتتنادى لما حد يحاول يفتح المودال وهو مقفول (مثلاً عشان يطلع توست)

export function setContactModalLocked(value, onBlockedCallback = null) {
    isLocked.value = value;
    onBlocked = value ? onBlockedCallback : null;
}

export function useContactModal() {
    const open = () => {
        if (isLocked.value) {
            onBlocked?.();
            return;
        }
        isOpen.value = true;
        document.body.style.overflow = 'hidden'; // Prevent scrolling when modal is open
    };

    const close = () => {
        isOpen.value = false;
        document.body.style.overflow = ''; // Restore scrolling
    };

    const toggle = () => {
        if (isOpen.value) {
            close();
        } else {
            open();
        }
    };

    return {
        isOpen,
        open,
        close,
        toggle
    };
}
