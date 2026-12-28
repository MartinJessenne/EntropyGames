<script setup>
/**
 * Un clip Manim joué clic par clic. Chaque étape s'arrête à l'instant inscrit dans data/clips.json ;
 * la première part à l'arrivée sur la slide. Le PDF et la vue d'ensemble montrent l'image fixe de l'arrêt.
 */
import { useNav, useSlideContext } from '@slidev/client'
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import clips from '../data/clips.json'

const props = defineProps({ name: { type: String, required: true }, alt: { type: String, required: true } })

const cues = clips[props.name]
const base = `${import.meta.env.BASE_URL}videos/${props.name}`
const { $clicksContext, $renderContext, $route, $nav } = useSlideContext()
const { isPrintMode } = useNav()

const still = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))
const active = computed(() => $nav.value.currentSlideNo === $route?.no)
const index = computed(() => Math.min(Math.max($clicksContext.current, 0), cues.length - 1))
const video = ref()
const key = Symbol(props.name)
let frame = 0

function halt() {
  cancelAnimationFrame(frame)
  video.value?.pause()
}

function playTo(i) {
  halt()
  const element = video.value
  element.currentTime = i ? cues[i - 1] : 0
  element.play().catch(() => { element.currentTime = cues[i] })
  const watchStop = () => {
    if (element.currentTime >= cues[i])
      halt()
    else
      frame = requestAnimationFrame(watchStop)
  }
  frame = requestAnimationFrame(watchStop)
}

function showEnd(i) {
  halt()
  video.value.currentTime = cues[i]
}

onMounted(() => {
  $clicksContext.register(key, { max: cues.length - 1, delta: cues.length - 1 })
  if (still.value)
    return
  watch([active, index], ([isActive, i], [wasActive, previous] = []) => {
    if (!isActive)
      halt()
    else if ((!wasActive && i === 0) || (wasActive && i === previous + 1))
      playTo(i)
    else
      showEnd(i)
  }, { immediate: true })
})
onUnmounted(() => {
  halt()
  $clicksContext.unregister(key)
})
</script>

<template>
  <img v-if="still" class="clip" :src="`${base}-${index}.png`" :alt="alt">
  <video v-else ref="video" class="clip" :src="`${base}.webm`" :aria-label="alt" muted playsinline preload="auto" />
</template>

<style scoped>
/* Le fond noir du clip disparaît dans celui de la slide. */
.clip { display: block; width: 100%; aspect-ratio: 1920 / 900; mix-blend-mode: screen; }
</style>
