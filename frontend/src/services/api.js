import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const todoAPI = {
  // Get all todos
  getTodos: async () => {
    console.log('Fetching todos from:', API_BASE_URL + '/todos');
    const response = await api.get('/todos');
    console.log('Todos response:', response.data);
    return response.data;
  },

  // Create a new todo
  createTodo: async (todoData) => {
    console.log('Creating todo:', todoData);
    console.log('Sending to:', API_BASE_URL + '/todos');
    const response = await api.post('/todos', todoData);
    console.log('Create response:', response.data);
    return response.data;
  },

  // Update a todo
  updateTodo: async (id, todoData) => {
    const response = await api.put(`/todos/${id}`, todoData);
    return response.data;
  },

  // Delete a todo
  deleteTodo: async (id) => {
    const response = await api.delete(`/todos/${id}`);
    return response.data;
  },

  // Get a single todo
  getTodo: async (id) => {
    const response = await api.get(`/todos/${id}`);
    return response.data;
  },
};

export default api;
