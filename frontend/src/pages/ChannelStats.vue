<template>
  <div class="flex flex-col min-h-screen">
    <!-- TopAppBar -->
    <header class="bg-surface dark:bg-surface flex justify-between items-center w-full px-margin-mobile md:px-margin-desktop h-16 fixed top-0 z-50">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-on-surface cursor-pointer md:hidden">menu</span>
        <h1 class="font-display-lg text-display-lg font-extrabold text-primary dark:text-primary tracking-tighter">Djtube</h1>
      </div>
      <div class="hidden md:flex items-center bg-surface-container-high rounded-full px-4 py-1.5 w-1/3 border border-outline-variant/30">
        <span class="material-symbols-outlined text-on-surface-variant mr-2">search</span>
        <input
          v-model="searchQuery"
          class="bg-transparent border-none focus:ring-0 text-body-lg w-full text-on-surface placeholder:text-on-surface-variant/50"
          placeholder="Search your content"
          type="text"
        />
      </div>
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-on-surface cursor-pointer hover:text-primary transition-colors">notifications</span>
        <div class="w-8 h-8 rounded-full overflow-hidden border border-primary/20">
          <img class="w-full h-full object-cover" :alt="avatarAlt" :src="avatarSrc" />
        </div>
      </div>
    </header>

    <div class="flex flex-1 pt-16 h-full overflow-hidden">
      <!-- SideNavBar -->
      <nav class="hidden md:flex flex-col gap-2 p-4 w-64 bg-surface-container dark:bg-surface-container border-r border-outline-variant fixed h-[calc(100vh-64px)] overflow-y-auto">
        <div class="mb-6 px-3">
          <h2 class="font-display-lg text-display-lg text-primary text-xl">Djtube Premium</h2>
          <p class="font-label-md text-label-md text-on-surface-variant opacity-70">Creator Studio</p>
        </div>

        <a
          v-for="item in navItems"
          :key="item.label"
          href="#"
          class="flex items-center gap-3 rounded-lg px-3 py-2 transition-all"
          :class="item.active
            ? 'bg-secondary-container text-on-secondary-container border-l-4 border-primary'
            : 'text-on-surface-variant hover:bg-surface-container-high'"
          @click.prevent="setActiveNav(item)"
        >
          <span class="material-symbols-outlined">{{ item.icon }}</span>
          <span class="font-label-md text-label-md">{{ item.label }}</span>
        </a>

        <div class="mt-auto pt-6">
          <button
            class="w-full py-3 bg-primary-container text-on-primary-container font-bold rounded-xl flex items-center justify-center gap-2 hover:opacity-90 active:scale-95 transition-all"
            @click="$emit('go-live')"
          >
            <span class="material-symbols-outlined">add_circle</span>
            Go Live
          </button>
        </div>
      </nav>

      <!-- Main Content Canvas -->
      <main class="flex-1 md:ml-64 bg-background overflow-y-auto custom-scrollbar">
        <div class="p-margin-mobile md:p-margin-desktop max-w-container-max mx-auto">
          <!-- Page Header -->
          <div class="flex flex-col md:flex-row md:items-end justify-between mb-8 gap-4">
            <div>
              <h2 class="font-headline-lg text-headline-lg mb-1">Channel content</h2>
              <p class="text-on-surface-variant text-body-sm">Manage your uploaded videos and monitor performance.</p>
            </div>
            <div class="flex items-center gap-3">
              <router-link 
                to="/channel-management" 
                class="px-6 py-2 bg-secondary-container text-on-secondary-container font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
              >
                <span class="material-symbols-outlined">settings</span>
                Channel Settings
              </router-link>
              <div
                class="bg-surface-container-high border border-outline-variant px-4 py-2 rounded-lg flex items-center gap-2 cursor-pointer hover:bg-surface-container-highest transition-colors"
                @click="$emit('filter')"
              >
                <span class="material-symbols-outlined text-sm">filter_list</span>
                <span class="text-label-md font-label-md">Filter</span>
              </div>
              <button
                class="px-6 py-2 bg-primary text-on-primary font-bold rounded-lg hover:opacity-90 transition-all flex items-center gap-2"
                @click="router.push('/upload-video')"
              >
                <span class="material-symbols-outlined">upload</span>
                Upload
              </button>
            </div>
          </div>

          <!-- Tabs/Chips -->
          <div class="flex items-center gap-2 mb-6 border-b border-outline-variant/30 pb-1">
            <button
              v-for="tab in tabs"
              :key="tab"
              class="px-4 py-2 transition-colors"
              :class="tab === activeTab
                ? 'text-primary font-bold border-b-2 border-primary'
                : 'text-on-surface-variant hover:text-on-surface'"
              @click="activeTab = tab"
            >
              {{ tab }}
            </button>
          </div>

          <!-- Content Table -->
          <div class="bg-surface-container-low rounded-xl overflow-hidden border border-outline-variant/20 shadow-2xl">
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse">
                <thead>
                  <tr class="bg-surface-container-high text-on-surface-variant font-label-md text-label-md uppercase tracking-wider">
                    <th class="px-6 py-4 font-semibold">Video</th>
                    <th class="px-6 py-4 font-semibold">Visibility</th>
                    <th class="px-6 py-4 font-semibold">Date</th>
                    <th class="px-6 py-4 font-semibold">Views</th>
                    <th class="px-6 py-4 font-semibold text-center">Engagement</th>
                    <th class="px-6 py-4 font-semibold text-right">Actions</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-outline-variant/10">
                  <tr
                    v-for="video in filteredVideos"
                    :key="video.id"
                    class="video-row transition-colors group"
                    @click="onRowClick(video)"
                  >
                    <td class="px-6 py-4 min-w-[300px]">
                      <div class="flex gap-4">
                        <div class="relative w-32 h-20 flex-shrink-0 rounded-lg overflow-hidden group-hover:ring-2 ring-primary transition-all">
                          <img class="w-full h-full object-cover" :alt="video.thumbnailAlt" :src="video.thumbnail" />
                          <span class="absolute bottom-1 right-1 bg-black/80 text-[10px] px-1 rounded text-white font-label-sm">{{ video.duration }}</span>
                        </div>
                        <div class="flex flex-col justify-center">
                          <h3 class="font-headline-md text-sm line-clamp-2 mb-1 group-hover:text-primary transition-colors">{{ video.title }}</h3>
                          <p class="text-xs text-on-surface-variant line-clamp-1">{{ video.description }}</p>
                        </div>
                      </div>
                    </td>
                    <td class="px-6 py-4">
                      <div class="flex items-center gap-2" :class="video.visibility === 'Public' ? 'text-primary' : 'text-on-surface-variant'">
                        <span
                          class="material-symbols-outlined text-lg"
                          :style="video.visibility === 'Public' ? { fontVariationSettings: `'FILL' 1` } : {}"
                        >{{ video.visibility === 'Public' ? 'public' : 'lock' }}</span>
                        <span class="text-body-sm">{{ video.visibility }}</span>
                      </div>
                    </td>
                    <td class="px-6 py-4">
                      <div class="flex flex-col">
                        <span class="text-body-sm font-medium">{{ video.date }}</span>
                        <span class="text-[10px] text-on-surface-variant">{{ video.status }}</span>
                      </div>
                    </td>
                    <td class="px-6 py-4 font-label-md text-label-md text-on-surface">{{ video.views }}</td>
                    <td class="px-6 py-4">
                      <div class="flex justify-center items-center gap-4 text-on-surface-variant">
                        <div class="flex items-center gap-1">
                          <span class="material-symbols-outlined text-sm">thumb_up</span>
                          <span class="text-xs">{{ video.likes }}</span>
                        </div>
                        <div class="flex items-center gap-1">
                          <span class="material-symbols-outlined text-sm">comment</span>
                          <span class="text-xs">{{ video.comments }}</span>
                        </div>
                      </div>
                    </td>
                    <td class="px-6 py-4 text-right">
                      <div class="flex justify-end gap-2">
                        <button
                          class="p-2 hover:bg-surface-container-highest rounded-full text-on-surface-variant hover:text-primary transition-all active:scale-90"
                          title="Edit"
                          @click.stop="$emit('edit-video', video)"
                        >
                          <span class="material-symbols-outlined text-xl">edit</span>
                        </button>
                        <button
                          class="p-2 hover:bg-error/10 rounded-full text-on-surface-variant hover:text-error transition-all active:scale-90"
                          title="Delete"
                          @click.stop="$emit('delete-video', video)"
                        >
                          <span class="material-symbols-outlined text-xl">delete</span>
                        </button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Pagination -->
            <div class="bg-surface-container-high px-6 py-4 flex items-center justify-between border-t border-outline-variant/30">
              <p class="text-body-sm text-on-surface-variant">Rows per page: <strong>{{ rowsPerPage }}</strong></p>
              <div class="flex items-center gap-6">
                <span class="text-body-sm text-on-surface-variant">{{ paginationLabel }}</span>
                <div class="flex gap-2">
                  <button
                    class="p-1 rounded-full hover:bg-surface-container-highest text-on-surface-variant disabled:opacity-30"
                    :disabled="currentPage === 1"
                    @click="currentPage--"
                  >
                    <span class="material-symbols-outlined">chevron_left</span>
                  </button>
                  <button
                    class="p-1 rounded-full hover:bg-surface-container-highest text-on-surface-variant disabled:opacity-30"
                    :disabled="currentPage * rowsPerPage >= totalVideos"
                    @click="currentPage++"
                  >
                    <span class="material-symbols-outlined">chevron_right</span>
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Footer Summary -->
          <div class="mt-12 grid grid-cols-1 md:grid-cols-3 gap-gutter-desktop">
            <div
              v-for="stat in computedStats"
              :key="stat.label"
              class="bg-surface-container-low p-6 rounded-xl border border-outline-variant/20 hover:border-primary/50 transition-colors"
            >
              <div class="flex items-center justify-between mb-4">
                <h4 class="text-label-md font-label-md text-on-surface-variant uppercase">{{ stat.label }}</h4>
                <span class="material-symbols-outlined text-primary">{{ stat.icon }}</span>
              </div>
              <div class="text-2xl font-bold">{{ stat.value }}</div>
              <div class="text-xs text-primary mt-2">{{ stat.delta }}</div>
            </div>
          </div>
        </div>
      </main>
    </div>

    <!-- BottomNavBar (Mobile only) -->
    <nav class="fixed bottom-0 left-0 w-full z-50 flex justify-around items-center py-2 md:hidden bg-surface-container-lowest dark:bg-surface-container-lowest shadow-lg border-t border-outline-variant/20">
      <a
        v-for="item in bottomNavItems"
        :key="item.label"
        href="#"
        class="flex flex-col items-center justify-center"
        :class="item.active ? 'text-primary font-bold' : 'text-on-surface-variant hover:text-on-surface'"
      >
        <span
          class="material-symbols-outlined"
          :style="item.active ? { fontVariationSettings: `'FILL' 1` } : {}"
        >{{ item.icon }}</span>
        <span class="font-label-sm text-label-sm">{{ item.label }}</span>
      </a>
    </nav>
  </div>
</template>

<script>
import { useRouter } from 'vue-router'

export default {
  name: 'DjtubeCreatorStudio',
  emits: ['go-live', 'filter', 'upload', 'edit-video', 'delete-video', 'row-click'],
  setup() {
    const router = useRouter()
    return { router }
  },
  props: {
    avatarSrc: {
      type: String,
      default:
        'https://lh3.googleusercontent.com/aida-public/AB6AXuCfG6WfTx95484HcmB0bKGQynYXJ1MACaQiEYzguFwz-HfP9xjcwqHwolvvUHocN3xjsFWzxld4umsy8ftF3Dl142ggYg4hHuZ2fptNih3CBitFJRi6XCjRYp4rcXOzgl7bhnJ-MQD6Ijije4hO_2htRBcR29N_urFFRKB2UyLVE91YbY0uJATroQp3Tc8Qoq_fFKtY3ry7kGMPmFarRnD_tkps9iqidcbUUlEApwetTNJ-ncIwacg',
    },
    avatarAlt: {
      type: String,
      default: 'Creator profile avatar',
    },
    videos: {
      type: Array,
      default: () => ([
        {
          id: 1,
          title: 'Deep House Sessions Vol. 24 | Midnight Echoes',
          description: 'Add a description to your video...',
          thumbnail:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuD7SiFfCPfLdMN7FDptJpHH3Q8PYJwt4ZyZwM1UBmAMk3tsGF8MRIxxXPkmOHBUrdXXHTuUnK-LFazPj8OipCwdy-cao57xS3eF_NDV61QzHptrWFY77u75KmKlcddGDusWqtabdL38p8Zsaol8U03QoLPxAvVYJ8LqFIdRMM8zXZBximSvqJ1rl_qNDDWquVv59isyuo-CLUdf73Qx-IF6OD3j6TabnfhmJKS3MKtd1iIcUuTzQZU',
          thumbnailAlt: 'Deep house DJ set thumbnail',
          duration: '12:45',
          visibility: 'Public',
          date: 'Oct 12, 2023',
          status: 'Published',
          views: '124.5K',
          likes: '8.2K',
          comments: '432',
        },
        {
          id: 2,
          title: 'Mastering the Beat: Workflow for 2024',
          description: 'How to optimize your music production flow.',
          thumbnail:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuBhQmETIZNdRl7ylsvDgw7rV6vUsSNiQLJRRy9BmGCBQqI1M39h-TgxSz1Uk5CrienJO56JhlASApLuUhU5p5Qs5yEaC7mM6crrbQNdaGmsVJOg5W9_x10pr3OkaYtyxr0TD9cn5_7R5EO_kqUNvWtVftdR97jU81r73nGV7bikBkxuYcYjVXz5bUag12913aXGFiXX1xEl2BbzpzP2d0PuXNu7xnKfK53hiWDoOPLKGoIRiQiTUwk',
          thumbnailAlt: 'Music production workflow tutorial thumbnail',
          duration: '08:12',
          visibility: 'Private',
          date: 'Oct 10, 2023',
          status: 'Uploaded',
          views: '45.2K',
          likes: '3.1K',
          comments: '118',
        },
        {
          id: 3,
          title: 'LIVE: Summer Festival Highlights',
          description: 'Relive the best moments from the main stage.',
          thumbnail:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuBrnvlK8FkwOOdpBbRKuw9CLBbpoPRjfhn4PrFbXlKMMEfp-rmt8N5nf0jcjIO0qK9boXBoS5UMKK2v5TZk-Szlghd42w0hzO59y12AoJdzhg5mxAypEnh17_ZJggIqTYgymFDPT45NClKqPBWw9cNe_rGPum8X3RtVtGYVC0kPYe5v4HpND7tPuxpZvSVAI26a0AKhBrbEQtTxNZWXL8wPZlOlBN9NVujmZ-FnjYsHvOnmtngS1k8',
          thumbnailAlt: 'Live festival highlights stage thumbnail',
          duration: '45:00',
          visibility: 'Public',
          date: 'Oct 05, 2023',
          status: 'Published',
          views: '322.9K',
          likes: '22K',
          comments: '1.2K',
        },
        {
          id: 4,
          title: 'Equipment Review: Pro Studio Gear 2024',
          description: 'Is this the new industry standard?',
          thumbnail:
            'https://lh3.googleusercontent.com/aida-public/AB6AXuDfr0oug7p3O7w6VPao6Z26kV6lggcde-tTp2jXj1nI2lmZzm9KCarj8sUMJeR-qlpS2MqSLQzwnHN7JdMi039BJ5Q7UJakBDEHr-azmKoklKQDIoVhYS7M3Cqe_l2JUM4O5Q4VMlJAWaJvae49S5O2nTkzbnvM_uh7Lqh3wq5_bUqGk1b_J3fFcO6m486ThduAnUfUmLpq1YmTX-Hta5J_gKviIjW_nqMH7lSj5ueyGjkk8uf9fyQ',
          thumbnailAlt: 'Pro studio headphones equipment review thumbnail',
          duration: '05:30',
          visibility: 'Public',
          date: 'Sep 28, 2023',
          status: 'Published',
          views: '8.9K',
          likes: '456',
          comments: '29',
        },
      ]),
    },
    totalVideos: {
      type: Number,
      default: 124,
    },
    rowsPerPage: {
      type: Number,
      default: 30,
    },
    stats: {
      type: Array,
      default: () => [],
    },
  },
  data() {
    return {
      searchQuery: '',
      activeTab: 'Videos',
      tabs: ['Videos', 'Live', 'Playlists', 'Podcasts'],
      currentPage: 1,
      navItems: [
        { label: 'Home', icon: 'home', active: false },
        { label: 'Library', icon: 'video_library', active: true },
        { label: 'Trending', icon: 'trending_up', active: false },
        { label: 'Subscriptions', icon: 'subscriptions', active: false },
      ],
      bottomNavItems: [
        { label: 'Home', icon: 'home', active: false },
        { label: 'Shorts', icon: 'movie_filter', active: false },
        { label: 'Library', icon: 'video_library', active: true },
        { label: 'Subs', icon: 'subscriptions', active: false },
      ],
      channelData: null,
      loading: true,
    }
  },
  computed: {
    filteredVideos() {
      if (!this.searchQuery.trim()) return this.videos
      const q = this.searchQuery.toLowerCase()
      return this.videos.filter(v => v.title.toLowerCase().includes(q))
    },
    paginationLabel() {
      const start = (this.currentPage - 1) * this.rowsPerPage + 1
      const end = Math.min(this.currentPage * this.rowsPerPage, this.totalVideos)
      return `${start}-${end} of ${this.totalVideos}`
    },
    computedStats() {
      if (this.channelData) {
        return [
          { label: 'Total Content', icon: 'movie', value: this.channelData.n_videos || 0, delta: 'Videos' },
          { label: 'Channel Views', icon: 'visibility', value: this.channelData.total_views || 0, delta: 'Total views' },
          { label: 'Total Subscribers', icon: 'group', value: this.channelData.n_subs || 0, delta: 'Subscribers' },
        ]
      }
      return this.stats
    },
  },
  methods: {
    setActiveNav(item) {
      this.navItems.forEach(n => { n.active = n.label === item.label })
    },
    onRowClick(video) {
      this.$emit('row-click', video)
    },
    async fetchChannelData() {
      this.loading = true
      try {
        const response = await fetch(`${import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'}/channel/my-channel`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        if (response.ok) {
          this.channelData = await response.json()
        }
      } catch (error) {
        console.error('Failed to fetch channel data:', error)
      } finally {
        this.loading = false
      }
    },
  },
  mounted() {
    this.fetchChannelData()
  },
}
</script>

<style scoped>
.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: #1c1b1b;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #353534;
  border-radius: 10px;
}

.video-row {
  cursor: pointer;
}
.video-row:hover {
  background-color: rgba(255, 180, 168, 0.05);
}
</style>