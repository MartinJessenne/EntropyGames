<script setup>
/** Le fil de l'exposé en quatre phrases, posé en bas de slide ; les `step` premières sont acquises. */
defineProps({ step: { type: Number, required: true } })
const steps = ['On compte des trajets', 'Le log en fait un jeu à gains', 'Le gain moyen existe', 'On sait le calculer']
</script>

<template>
  <ol class="fil" aria-label="Le fil de l'exposé">
    <li v-for="(label, i) in steps" :key="label" :class="{ done: i < step }">{{ label }}</li>
  </ol>
</template>

<style scoped>
.slidev-layout .fil { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: auto 0 0; padding: 16px 0 0; list-style: none; }
.slidev-layout .fil li { margin: 0; padding-top: 7px; border-top: 4px solid #2b3447; color: var(--muted); font-size: 16px; line-height: 1.3; }
.slidev-layout .fil li.done { border-color: var(--ink); color: var(--ink); font-weight: 600; }
</style>
