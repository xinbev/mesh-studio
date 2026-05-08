<template>
  <div class="app">


    <div class="all">
      <Enter :change="change" />
      <!-- <enter1/> -->
      <enter2 />
      <enter3 />
      <enter4 />
      <enter5 />
    </div>
  </div>

</template>

<script setup>
import Enter from "./enter.vue"
import enter1 from "./enter1.vue";
import enter2 from "./enter2.vue";
import enter3 from "./enter3.vue";
import enter4 from "./enter4.vue";
import enter5 from "./enter5.vue";
import { ref } from 'vue'

var isShow = ref(false)
const change = () => {
  isShow.value = !isShow.value
}
</script>

<style lang='scss' scoped></style>