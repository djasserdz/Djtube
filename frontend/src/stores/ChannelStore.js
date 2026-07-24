import api from "../service/api"
import { ref } from "vue"
import { defineStore} from "pinia"

export const useChannelStore = defineStore('channel',() => {

    const channel = ref(null)


    async function create_channel(formData){
        try {
            const response = await api.post('v1/channel/', formData)
            return response.data
        } catch (error) {
            console.error('Error creating channel:', error)
            throw error
        }
    }

    async function get_by_id(channel_id){
        try {
            const response = await api.get(`v1/channel/${channel_id}`)
            return response.data
        } catch (error) {
            console.error('Error getting channel:', error)
            throw error
        }
    }

    async function get_by_handle(handle){
        try {
            const response = await api.get(`v1/channel/handle/${handle}`)
            return response.data
        } catch (error) {
            console.error('Error getting channel by handle:', error)
            throw error
        }
    }

    async function get_my_channel(){
        try {
            const response = await api.get('v1/channel/my-channel')
            return response.data
        } catch (error) {
            console.error('Error getting my channel:', error)
            throw error
        }
    }

    async function update_channel(channel_id, formData){
        try {
            const response = await api.put(`v1/channel/${channel_id}`, formData)
            return response.data
        } catch (error) {
            console.error('Error updating channel:', error)
            throw error
        }
    }

    async function delete_channel(channel_id){
        try {
            const response = await api.delete(`v1/channel/${channel_id}`)
            return response.data
        } catch (error) {
            console.error('Error deleting channel:', error)
            throw error
        }
    }

    async function search_channels(query, skip = 0, limit = 20){
        try {
            if (!query || query.length < 2) {
                return []
            }
            const response = await api.get('v1/channel/search', {
                params: { query, skip, limit }
            })
            return response.data
        } catch (error) {
            console.error('Error searching channels:', error)
            return []
        }
    }

    return {
        channel,
        create_channel,
        get_by_id,
        get_by_handle,
        get_my_channel,
        update_channel,
        delete_channel,
        search_channels,
        get_files
    }
})