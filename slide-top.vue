<!-- Pied de page, posé par-dessus chaque slide, donc aussi dans le PDF : la partie, l'article dont on parle, le numéro. -->
<template>
  <footer v-if="$page > 1">
    <span>{{ $frontmatter.partie }}</span>
    <span class="article">{{ $frontmatter.article }}</span>
    <span>{{ $page }}</span>
  </footer>
</template>

<style scoped>
footer { position: absolute; inset: auto 46px 13px; display: grid; grid-template-columns: 1fr auto 1fr; color: var(--muted); font: 14px var(--body); }
.article { color: var(--ink); }
footer > :last-child { text-align: right; }
</style>
