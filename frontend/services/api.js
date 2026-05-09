import axios from 'axios';

const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000,
});

export default {
  getStructures() {
    return apiClient.get('/structures');
  },
  getStructure(id) {
    return apiClient.get(`/structures/${id}`);
  },
};
