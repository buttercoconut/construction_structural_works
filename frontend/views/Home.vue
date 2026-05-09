<template>
  <div class="home">
    <h1>Structure List</h1>
    <ul>
      <li v-for="structure in structures" :key="structure.id">
        <router-link :to="{ name: 'StructureDetail', params: { id: structure.id } }">
          {{ structure.name }}
        </router-link>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '../services/api.js';

const structures = ref([]);

onMounted(async () => {
  const res = await api.getStructures();
  structures.value = res.data;
});
</script>

<style scoped>
.home {
  padding: 1rem;
}
</style>
