<template>
  <div class="enter3">
    <div class="title" :class="{ 'element-enter1': isEnter1 }">
      <h1>Looking Forward</h1>
      <p>
        More features are being updated
      </p>
    </div>
    <div class="table" :class="{ 'element-enter2': isEnter2 }">
      <!-- 7个模块 -->
      <div class="ele6 ele">
        <div class="img imggap">
          <img src="../../assets/3-7.jpg">
          <img src="../../assets/3-9.jpg">
        </div>
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>
      <div class="ele7 ele">
        <img src="../../assets/3-8.png">
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>

      <div class="ele6 ele">
        <div class="img imggap">
          <img src="../../assets/3-10.webp">
          <img src="../../assets/3-11.webp">
        </div>
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>
      <div class="ele7 ele">
        <img src="../../assets/3-12.png">
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>

      <div class="ele3 ele">
        <div class="img">
          <img src="../../assets/3-4.webp">
          <img src="../../assets/3-1.jpg">
          <img src="../../assets/3-3.png">
          <img src="../../assets/3-2.png">
        </div>
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>
      <div class="ele4 ele">
        <img src="../../assets/3-6.gif">
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>
      <div class="ele5 ele">
        <img src="../../assets/3-5.gif">
        <div class="text">
          <h2>Lightening speed</h2>
          <p>Stop losing days for modeling and texturing 3D can be done ine just minutes</p>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from "vue";
const isEnter1 = ref(false)
const isEnter2 = ref(false)
const handleScroll = (event) => {
  let scrollY = window.pageYOffset
  // console.log(scrollY);
  if (scrollY >= 945) {
    isEnter1.value = true
  }
  if (scrollY >= 1000) {
    isEnter2.value = true
  }
}
onMounted(() => {
  window.addEventListener('scroll', handleScroll, true)
})
onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<style lang='scss' scoped>
.enter3 {
  background-color: #000;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100vw;
  height: 1800px;

  .imggap {
    gap: 50px;
    display: flex;
    margin-top: 20px;
  }

  // 第一组动画--从上到下
  @keyframes Enter1 {
    0% {
      opacity: 0;
      transform: translateY(-50%);
    }

    100% {
      opacity: 100%;
      transform: none;
    }
  }

  .element-enter1 {
    animation-name: Enter1;
    animation-duration: 2s;
  }

  @keyframes Enter2 {
    0% {
      opacity: 0;
      transform: translateY(-10%);
    }

    100% {
      opacity: 100%;
      transform: none;
    }
  }

  .element-enter2 {
    animation-name: Enter2;
    animation-duration: 2s;
  }

  .title {
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    align-items: center;
    margin-top: 200px;
    height: 200px;

    h1 {
      font-family: "Furore";
      font-size: 50px;
      margin-bottom: 20px;
    }
  }

  .table {
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    grid-template-rows: 1fr 1fr 1fr;
    margin-left: 250px;
    margin-right: 250px;
    gap: 15px;

    .ele {
      border-radius: 20px;
      background: #171717;
      display: flex;
      flex-direction: column;
      align-items: center;
      height: 400px;
      border: 2px solid rgb(49, 49, 49);
      padding: 5px;

      img {
        height: 288px;
      }

      .text {
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-content: center;

        h2 {
          font-size: 10px;
          text-align: center;
          margin-top: 20px;
        }

        p {
          margin-top: 10px;
          text-align: center;
          font-size: 8px;
          color: rgba(255, 255, 255, 0.411);
        }
      }
    }

    .ele1 {
      border-right: 1px solid rgb(37, 37, 37);
      border-bottom: 1px solid rgb(37, 37, 37);

      img {
        width: 243px;
        height: 288px;
      }

    }

    .ele2 {
      grid-column-start: 2;
      grid-column-end: 4;
      border-left: 1px solid rgb(37, 37, 37);
      border-bottom: 1px solid rgb(37, 37, 37);
      margin-left: 10px;

      img {
        width: 720px;
        height: 288px;
      }
    }

    .ele3 {
      border-right: 1px solid rgb(37, 37, 37);
      border-top: 1px solid rgb(37, 37, 37);
      border-bottom: 1px solid rgb(37, 37, 37);

      .img {
        display: grid;
        grid-template-columns: 1fr 1fr;
        grid-template-columns: 1fr 1fr;
        margin-top: 35px;
        gap: 5px;

        img {
          width: 156px;
          height: 124px;
          border-radius: 10px;
        }
      }
    }

    .ele6 {
      grid-column-start: 1;
      grid-column-end: 3;
      border-top: 1px solid rgb(37, 37, 37);
      border-right: 1px solid rgb(37, 37, 37);
    }

    .ele7 {
      border-left: 1px solid rgb(37, 37, 37);
      border-top: 1px solid rgb(37, 37, 37);
    }
  }
}
</style>