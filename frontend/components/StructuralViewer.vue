<template>
  <div class="viewer">
    <p>3D Viewer placeholder for model: {{ modelUrl }}</p>
    <!-- In real implementation, integrate Three.js or Babylon.js to render the model -->
  </div>
</template>

<script setup>
import { defineProps } from 'vue';
const props = defineProps({
  modelUrl: { type: String, required: true },
});
</script>

<style scoped>
.viewer {
  width: 100%;
  height: 500px;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #ccc;
}
</style>
