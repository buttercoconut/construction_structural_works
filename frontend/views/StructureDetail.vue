<template>
  <div class="detail">
    <h1>{{ structure.name }}</h1>
    <div v-if="structure.modelUrl">
      <StructuralViewer :model-url="structure.modelUrl" />
    </div>
    <div v-else>
      <p>No 3D model available.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '../services/api.js';
import StructuralViewer from '../components/StructuralViewer.vue';

const props = defineProps({
  id: { type: String, required: true },
});

const structure = ref({});

onMounted(async () => {
  const res = await api.getStructure(props.id);
  structure.value = res.data;
});
</script>

<style scoped>
.detail {
  padding: 1rem;
}
</style>
