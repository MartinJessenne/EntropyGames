<template>
  <div class="slidev-layout cover-layout"><slot /></div>
</template>

<style>
.cover-layout.slidev-layout { display: flex; flex-direction: column; justify-content: center; padding: 0 84px; }
.cover-layout.slidev-layout h1 { font-size: 78px; font-weight: 700; margin-bottom: 18px; }
.cover-layout .big { font-weight: 400; max-width: 24em; margin-bottom: 44px; }
</style>
