import { createRouter, createWebHistory } from 'vue-router';
import Home from '../views/Home.vue';
import StructureDetail from '../views/StructureDetail.vue';

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/structures/:id', name: 'StructureDetail', component: StructureDetail, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
