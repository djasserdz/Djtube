<template>
  <div class="video-player-container bg-black rounded-xl overflow-hidden shadow-2xl">
    <video
      ref="videoElement"
      class="w-full aspect-video bg-black"
      @click="togglePlay"
      @timeupdate="updateProgress"
      @loadedmetadata="onMetadataLoaded"
      @waiting="onBuffering"
      @playing="onPlaying"
      @pause="onPause"
    ></video>
    
    <!-- Custom Controls -->
    <div 
      class="custom-controls absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-4 transition-opacity duration-300"
      :class="{ 'opacity-0': !showControls }"
      @mouseenter="showControls = true"
      @mouseleave="showControls = false"
    >
      <!-- Progress Bar -->
      <div class="mb-4 group">
        <div 
          ref="progressBar"
          class="h-1 bg-gray-600 rounded-full cursor-pointer relative"
          @click="seekVideo"
        >
          <div 
            class="h-full bg-primary rounded-full relative"
            :style="{ width: progressPercentage + '%' }"
          >
            <div class="absolute right-0 top-1/2 -translate-y-1/2 w-3 h-3 bg-white rounded-full opacity-0 group-hover:opacity-100 transition-opacity"></div>
          </div>
        </div>
      </div>
      
      <!-- Control Buttons -->
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-4">
          <!-- Play/Pause -->
          <button @click="togglePlay" class="text-white hover:text-primary transition-colors">
            <span class="material-symbols-outlined text-2xl">
              {{ isPlaying ? 'pause' : 'play_arrow' }}
            </span>
          </button>
          
          <!-- Volume -->
          <div class="flex items-center gap-2">
            <button @click="toggleMute" class="text-white hover:text-primary transition-colors">
              <span class="material-symbols-outlined text-xl">
                {{ isMuted ? 'volume_off' : 'volume_up' }}
              </span>
            </button>
            <input
              type="range"
              min="0"
              max="1"
              step="0.1"
              v-model="volume"
              @input="updateVolume"
              class="w-20 h-1 accent-primary cursor-pointer"
            />
          </div>
          
          <!-- Time -->
          <div class="text-white text-sm font-mono">
            {{ formatTime(currentTime) }} / {{ formatTime(duration) }}
          </div>
        </div>
        
        <div class="flex items-center gap-4">
          <!-- Quality Selector -->
          <div class="relative">
            <button 
              @click="showQualityMenu = !showQualityMenu"
              class="text-white hover:text-primary transition-colors flex items-center gap-1"
            >
              <span class="material-symbols-outlined text-xl">settings</span>
              <span class="text-sm">{{ currentQuality }}</span>
            </button>
            
            <div 
              v-if="showQualityMenu"
              class="absolute bottom-full right-0 mb-2 bg-gray-900 rounded-lg shadow-xl overflow-hidden min-w-[120px] z-10"
            >
              <button
                v-for="level in qualityLevels"
                :key="level.label"
                @click="changeQuality(level)"
                class="w-full px-4 py-2 text-left text-white hover:bg-gray-800 transition-colors text-sm"
                :class="{ 'bg-primary': currentQuality === level.label }"
              >
                {{ level.label }}
              </button>
            </div>
          </div>
          
          <!-- Fullscreen -->
          <button @click="toggleFullscreen" class="text-white hover:text-primary transition-colors">
            <span class="material-symbols-outlined text-xl">
              {{ isFullscreen ? 'fullscreen_exit' : 'fullscreen' }}
            </span>
          </button>
        </div>
      </div>
    </div>
    
    <!-- Play Button Overlay -->
    <div 
      v-if="!isPlaying && !hasStarted"
      class="absolute inset-0 flex items-center justify-center bg-black/30 cursor-pointer"
      @click="togglePlay"
    >
      <div class="w-16 h-16 bg-primary/80 rounded-full flex items-center justify-center hover:bg-primary transition-colors">
        <span class="material-symbols-outlined text-white text-4xl">play_arrow</span>
      </div>
    </div>
    
    <!-- Buffering Indicator -->
    <div v-if="isBuffering" class="absolute inset-0 flex items-center justify-center bg-black/50">
      <span class="material-symbols-outlined text-white text-4xl animate-spin">progress_activity</span>
    </div>
  </div>
</template>

<script>
import Hls from 'hls.js'

export default {
  name: 'VideoPlayer',
  props: {
    videoUrl: {
      type: String,
      required: true
    }
  },
  data() {
    return {
      hls: null,
      videoElement: null,
      progressBar: null,
      isPlaying: false,
      isMuted: false,
      isFullscreen: false,
      isBuffering: false,
      hasStarted: false,
      showControls: true,
      showQualityMenu: false,
      volume: 1,
      currentTime: 0,
      duration: 0,
      currentQuality: 'Auto',
      qualityLevels: [],
      controlsTimeout: null
    }
  },
  computed: {
    progressPercentage() {
      if (this.duration === 0) return 0
      return (this.currentTime / this.duration) * 100
    }
  },
  mounted() {
    this.videoElement = this.$refs.videoElement
    this.progressBar = this.$refs.progressBar
    this.initPlayer()
    
    this.setupAutoHideControls()
  },
  beforeUnmount() {
    this.cleanup()
  },
  watch: {
    videoUrl(newUrl) {
      this.initPlayer()
    }
  },
  methods: {
    initPlayer() {
      this.cleanup()
      
      const videoUrl = this.videoUrl
      
      if (Hls.isSupported()) {
        // Extract base URL for relative segment loading
        const baseUrl = videoUrl.substring(0, videoUrl.lastIndexOf('/'))
        
        this.hls = new Hls({
          enableWorker: true,
          lowLatencyMode: true,
          maxBufferLength: 30,
          maxMaxBufferLength: 60,
          fragLoadingTimeOut: 20000,
          fragLoadingMaxRetry: 3,
          fragLoadingRetryDelay: 1000,
          manifestLoadingTimeOut: 10000,
          manifestLoadingMaxRetry: 2,
          manifestLoadingRetryDelay: 1000,
          levelLoadingTimeOut: 15000,
          levelLoadingMaxRetry: 3,
          levelLoadingRetryDelay: 1000,
          // Set base URL for loading segments
          xhrSetup: (xhr, url) => {
            // If the URL is relative, prepend the base URL
            if (url.startsWith('http') === false) {
              xhr.open('GET', `${baseUrl}/${url}`)
            } else {
              xhr.open('GET', url)
            }
          }
        })
        
        this.hls.loadSource(videoUrl)
        this.hls.attachMedia(this.videoElement)
        
        this.hls.on(Hls.Events.MANIFEST_PARSED, (event, data) => {
          console.log('HLS manifest parsed:', data)
          if (data.levels && data.levels.length > 0) {
            this.updateQualityLevels(data.levels)
            this.currentQuality = 'Auto'
          }
        })
        
        this.hls.on(Hls.Events.LEVELS_UPDATED, (event, data) => {
          console.log('HLS levels updated:', data)
          this.updateQualityLevels(data.levels)
        })
        
        this.hls.on(Hls.Events.ERROR, (event, data) => {
          console.error('HLS error:', data)
          if (data.fatal) {
            switch (data.type) {
              case Hls.ErrorTypes.NETWORK_ERROR:
                console.log('Network error, trying to recover...')
                this.hls.startLoad()
                break
              case Hls.ErrorTypes.MEDIA_ERROR:
                console.log('Media error, trying to recover...')
                this.hls.recoverMediaError()
                break
              default:
                console.log('Fatal error, destroying HLS instance')
                this.hls.destroy()
                break
            }
          } else {
            // Non-fatal errors like bufferSeekOverHole
            console.log('Non-fatal HLS error:', data.type, data.details)
          }
        })
        
        // Handle segment loading to construct proper URLs
        this.hls.on(Hls.Events.FRAG_LOADING, (event, data) => {
          console.log('Loading fragment:', data.frag.url)
        })
      } else if (this.videoElement.canPlayType('application/vnd.apple.mpegurl')) {
        // Native HLS support (Safari)
        this.videoElement.src = videoUrl
      }
    },
    
    cleanup() {
      if (this.hls) {
        this.hls.destroy()
        this.hls = null
      }
      if (this.videoElement) {
        this.videoElement.pause()
        this.videoElement.src = ''
      }
    },
    
    togglePlay() {
      if (this.videoElement.paused) {
        this.videoElement.play()
        this.hasStarted = true
      } else {
        this.videoElement.pause()
      }
    },
    
    toggleMute() {
      this.videoElement.muted = !this.videoElement.muted
      this.isMuted = this.videoElement.muted
    },
    
    updateVolume() {
      this.videoElement.volume = this.volume
      this.videoElement.muted = this.volume === 0
      this.isMuted = this.videoElement.muted
    },
    
    seekVideo(event) {
      const rect = this.progressBar.getBoundingClientRect()
      const pos = (event.clientX - rect.left) / rect.width
      this.videoElement.currentTime = pos * this.duration
    },
    
    toggleFullscreen() {
      if (!document.fullscreenElement) {
        this.videoElement.requestFullscreen()
        this.isFullscreen = true
      } else {
        document.exitFullscreen()
        this.isFullscreen = false
      }
    },
    
    updateProgress() {
      this.currentTime = this.videoElement.currentTime
    },
    
    onMetadataLoaded() {
      this.duration = this.videoElement.duration
    },
    
    onBuffering() {
      this.isBuffering = true
    },
    
    onPlaying() {
      this.isPlaying = true
      this.isBuffering = false
    },
    
    onPause() {
      this.isPlaying = false
    },
    
    updateQualityLevels(levels) {
      // Add "Auto" option at the beginning
      this.qualityLevels = [
        { height: 0, label: 'Auto', level: -1 },  // -1 means auto
        ...levels.map((level, index) => ({
          height: level.height,
          label: `${level.height}p`,
          level: index
        }))
      ]
    },
    
    changeQuality(level) {
      if (this.hls && level.level !== undefined) {
        this.hls.currentLevel = level.level
        this.currentQuality = level.label
        this.showQualityMenu = false
      }
    },
    
    formatTime(seconds) {
      if (isNaN(seconds)) return '0:00'
      const mins = Math.floor(seconds / 60)
      const secs = Math.floor(seconds % 60)
      return `${mins}:${secs.toString().padStart(2, '0')}`
    },
    
    setupAutoHideControls() {
      const resetTimeout = () => {
        clearTimeout(this.controlsTimeout)
        if (this.isPlaying) {
          this.controlsTimeout = setTimeout(() => {
            this.showControls = false
          }, 3000)
        }
      }
      
      this.videoElement.addEventListener('mousemove', resetTimeout)
      this.videoElement.addEventListener('click', resetTimeout)
      resetTimeout()
    }
  }
}
</script>

<style scoped>
.video-player-container {
  position: relative;
}

.custom-controls {
  background: linear-gradient(to top, rgba(0, 0, 0, 0.8), transparent);
}

.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

input[type="range"] {
  -webkit-appearance: none;
  appearance: none;
  background: transparent;
}

input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: white;
  cursor: pointer;
}

input[type="range"]::-moz-range-thumb {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: white;
  cursor: pointer;
  border: none;
}
</style>
