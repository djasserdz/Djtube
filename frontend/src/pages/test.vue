<template>
   <p v-if="data"> {{ data }}</p>
   <button @click="test">Test Login</button>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../stores/AuthStore';

const AuthStore = useAuthStore()

const data = ref(null)

async function test(){
    try{
      const res = await AuthStore.login({email:"Djasserdz2005@gmail.com",password:"Djasserdz2005"})
      console.log(res)
    }
    catch(e){
        console.log(`error : ${e}`)
    }
}

</script>