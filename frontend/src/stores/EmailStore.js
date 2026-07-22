import api from "../service/api"
import { defineStore } from 'pinia'


export const useEmailStore = defineStore('email',()=>{
  async function resendVerification(email){
    try{
       const response = await api.post("v1/email/resend-verification",{
         email:email
       })
       return response.data
    }catch(e){
      console.error(`error : ${e}`)
      throw e
    }
  }
  async function verifyemail(token){
    try{
       const response = await api.get('v1/email/verify',{
        token : token
       })
       return response.data
    }catch(e){
        console.error(`error : ${e}`)
        throw e
    }
  }

  return {
    resendVerification,
    verifyemail
  }
})