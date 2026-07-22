import api from "../service/api";
import { defineStore } from "pinia";

export const useUserAuth = defineStore('user',()=>{
    async function updateUser(user_id,cred){
        try{
            const response = await api.put(`v1/users/${user_id}`,cred)
            console.log(response);
        }
        catch(e){
            console.log(e)
        }
    }

    async function deleteUser(user_id){
        try{
            const response = await api.delete(`v1/users/${user_id}`)
            console.log(response)
        }catch(e){
            console.log(e)
        }
    }

    return {
        updateUser,
        deleteUser
    }
})