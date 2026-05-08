<template>
  <div class="enter2">
    <!-- 标题部分 -->
    <div class="title" :class="{ 'element-enter1': isEnter }">
      <h1>Generate your own cartoon 3D character model</h1>
      <p>
        Turn your personal picture into a 2D cartoon character and then into a 3D cartoon model
      </p>
    </div>
    <!-- 内容展示部分 -->
    <div class="content">
      <div class="left">
        <!-- <div class="text liter" @mouseover="video1=true" @mouseleave="video1=false"> -->
        <div class="text liter" @mouseover="vi1()" :class="{ isWhite: white1 }">
          <h1>Cartoonize your image</h1>
          <p>
            Transform your photos into a variety of stylized images, and retain the graphic character
          </p>
        </div>
        <!-- <div class="image liter" @mouseover="video2=true" @mouseleave="video2=false"> -->
        <div class="text liter" @mouseover="vi2()" :class="{ isWhite: white2 }">
          <h1>Text to item images</h1>
          <p>
            Draw the object you want through your description
          </p>
        </div>
        <!-- <div class="texturing liter" @mouseover="video3=true" @mouseleave="video3=false"> -->
        <div class="text liter" @mouseover="vi3()" :class="{ isWhite: white3 }">
          <h1>Convert to 3D model</h1>
          <p>
            Transform images into high-quality 3D models in seconds
          </p>
        </div>
      </div>
      <div class="right">
        <div class="obtain">
          <!-- <img src="../../assets/video1.png" v-show="video1" /> -->
          <div class="img" v-show="video1">
            <img src="../../assets/2-1.png" alt="">
            <img src="../../assets/2-2.jpg" alt="">
            <img src="../../assets/2-3.png" alt="">
            <img src="../../assets/2-1-1.png" alt="">
            <img src="../../assets/2-2-1.png" alt="">
            <img src="../../assets/2-3-1.png" alt="">
          </div>
          <!-- <img src="../../assets/video2.png" v-show="video2" /> -->
          <div class="img2" v-show="video2">
            <span>Bear</span>
            <span>Tiger</span>
            <span>Duck</span>
            <span>Sofa</span>
            <img src="../../assets/2-4.png" alt="">
            <img src="../../assets/2-5.png" alt="">
            <img src="../../assets/2-6.png" alt="">
            <img src="../../assets/2-7.png" alt="">
          </div>
          <img src="../../assets/video3.png" v-show="video3" />
          <!-- <video src=""></video> -->
        </div>
        <div class="card"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from "vue";
const isEnter = ref(false)

const handleScroll = (event) => {
  let scrollY = window.pageYOffset
  // console.log(scrollY);
  if (scrollY >= 122) {
    isEnter.value = true
  }
}
onMounted(() => {
  window.addEventListener('scroll', handleScroll, true)
})
onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})

let video1 = ref(true);
let video2 = ref(false);
let video3 = ref(false);
let white1 = ref(true);
let white2 = ref(false);
let white3 = ref(false);
function vi1() {
  video2.value = false;
  video3.value = false;
  video1.value = true;
  white1.value = true;
  white2.value = false;
  white3.value = false;
}
function vi2() {
  video1.value = false;
  video3.value = false;
  video2.value = true;
  white2.value = true;
  white3.value = false;
  white1.value = false;
}
function vi3() {
  video2.value = false;
  video1.value = false;
  video3.value = true;
  white3.value = true;
  white2.value = false;
  white1.value = false;
}
</script>

<style lang='scss' scoped>
.enter2 {
  // font-family: "Furore";
  background-color: #000;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100vw;
  height: 916px;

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

  .title {

    margin: 0 auto;
    display: flex;
    flex-direction: column;
    align-items: center;
    margin-top: 100px;

    h1 {
      font-family: "Furore";
      overflow: hidden;
      font-size: 50px;
      margin-bottom: 20px;
    }

    p {
      overflow: hidden;
    }
  }

  .content {
    display: flex;
    justify-content: space-around;
    gap: 180px;

    .left {
      display: flex;
      flex-direction: column;
      align-items: start;
      margin-top: 120px;

      .liter {
        margin-bottom: 20px;
        width: 416px;
        height: 170px;

        h1 {
          color: rgba(255, 255, 255, 0.411);
          font-size: 30px;
          font-weight: 700;
        }

        p {
          margin-top: 30px;
          color: rgba(255, 255, 255, 0.411);
        }
      }

      .liter:hover {
        color: white;
      }
    }

    .right {
      margin-top: 120px;

      .obtain {
        img {
          width: 576px;
          height: 576px;
        }

        .img {
          display: grid;
          grid-template-columns: 1fr 1fr 1fr;
          grid-template-rows: 1fr 1fr;
          margin-top: 35px;
          gap: 40px;

          img {
            width: 160px;
            height: 170px;
            border-radius: 10px;
          }
        }

        .img2 {
          display: grid;
          grid-template-columns: 1fr 1fr 1fr 1fr;
          grid-template-rows: 1fr 1fr;
          margin-top: 35px;
          gap: 20px;

          span {
            line-height: 200px;
            margin-left: 50px;
          }

          img {
            width: 160px;
            height: 170px;
            border-radius: 10px;
          }
        }
      }
    }
  }

  .content .left .isWhite {
    h1 {
      color: white;
    }

    p {
      color: white;
    }
  }
}
</style>