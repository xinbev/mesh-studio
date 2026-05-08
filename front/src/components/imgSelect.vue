<template>
    <div>
        <input type="file" @change="handleFileInputChange" accept="image/*">
        <div v-if="selectedImage" style="max-width: 100%; max-height: 100%;">
            <img :src="selectedImage" alt="Selected Image" style="max-width: 100%; max-height: 100%;">
        </div>
        <div v-if="previewImage"
            style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.7); z-index: 999; display: flex; justify-content: center; align-items: center;">
            <div style="max-width: 90%; max-height: 90%; overflow: auto;">
                <img :src="previewImage" alt="Preview Image" style="max-width: 100%; max-height: 100%;">
                <button @click="closePreview">Close Preview</button>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    data() {
        return {
            selectedImage: null,
            previewImage: null
        };
    },
    methods: {
        handleFileInputChange(event) {
            const file = event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = () => {
                    this.selectedImage = reader.result;
                };
                reader.readAsDataURL(file);
            }
        },
        openPreview() {
            this.previewImage = this.selectedImage;
        },
        closePreview() {
            this.previewImage = null;
        }
    }
};
</script>

<style scoped>
/* Add your custom styles here */
</style>
