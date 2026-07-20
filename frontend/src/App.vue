<template>
  <div id="app">
    <header>
      <h1>FastAPI + Vue.js Boilerplate</h1>
    </header>
    <main>
      <div class="health-check">
        <h2>Health Check</h2>
        <button @click="checkHealth">Check Backend Health</button>
        <div v-if="healthStatus" class="status">
          <p><strong>Status:</strong> {{ healthStatus.status }}</p>
          <p><strong>Database:</strong> {{ healthStatus.database }}</p>
          <p v-if="healthStatus.error"><strong>Error:</strong> {{ healthStatus.error }}</p>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'App',
  data() {
    return {
      healthStatus: null
    }
  },
  methods: {
    async checkHealth() {
      try {
        const response = await axios.get('/api/v1/health');
        this.healthStatus = response.data;
      } catch (error) {
        this.healthStatus = {
          status: 'error',
          database: 'unknown',
          error: error.message
        };
      }
    }
  }
}
</script>

<style>
#app {
  font-family: Arial, sans-serif;
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

header {
  text-align: center;
  margin-bottom: 40px;
}

.health-check {
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

button {
  padding: 10px 20px;
  background-color: #42b883;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}

button:hover {
  background-color: #3aa876;
}

.status {
  margin-top: 20px;
  padding: 15px;
  background-color: #f5f5f5;
  border-radius: 4px;
}
</style>
