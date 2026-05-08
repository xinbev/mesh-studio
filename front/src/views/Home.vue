<template>
  <div class="app">
    <div class="all">
      <Enter :change="change" />
      <enter2 />
      <enter3 />
      <enter4 />
      <enter5 />
    </div>
  </div>
</template>

<script setup>
import Enter from "../components/HOME/enter.vue";
import enter2 from "../components/HOME/enter2.vue";
import enter3 from "../components/HOME/enter3.vue";
import enter4 from "../components/HOME/enter4.vue";
import enter5 from "../components/HOME/enter5.vue";
import { ref } from "vue";

const isShow = ref(false);
const change = () => {
  isShow.value = !isShow.value;
};
</script>

<style lang="scss" scoped></style>
