<!-- Pied de page, posé par-dessus chaque slide, donc aussi dans le PDF. -->
<template>
  <footer v-if="$page > 1">
    <span>{{ $frontmatter.partie }}</span>
    <span>{{ $page }}</span>
  </footer>
</template>

<style scoped>
footer { position: absolute; inset: auto 46px 13px; display: flex; justify-content: space-between; color: var(--muted); font: 14px var(--body); }
</style>
