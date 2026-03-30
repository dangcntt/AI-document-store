<template>
  <div class="markdown-container glass-panel animate-fade-in">
    <div v-html="renderedMarkdown" class="markdown-body p-6"></div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import MarkdownIt from 'markdown-it';

const props = defineProps({
  content: {
    type: String,
    required: true
  }
});

const md = new MarkdownIt({
  html: true,
  linkify: true,
  typographer: true
});

const renderedMarkdown = computed(() => {
  return md.render(props.content);
});
</script>

<style scoped>
.markdown-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 32px;
  background: var(--surface);
  box-shadow: 0 10px 40px rgba(0,0,0,0.3);
}
</style>
