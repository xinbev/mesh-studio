<template>
  <div class="enter5">
    <div class="back">
      <div class="card">
        <!-- 文字标题部分 -->
        <div class="literature">
          <div class="title1">
          <p class="color">ARTISTRY REIMAGINED</p>
        </div>
        <div class="title2">
          <h1>Unleash your 3D creativity</h1>
        </div>
        <div class="title3">
          <p>Join our journey in building the tools made for future content creation</p>
        </div>
        </div>
        <!-- 按钮组合 -->
        <div class="btn">
          <div class="btn1">
            <el-button type="primary" size="large" round color="#55e0f9">Try for free <el-icon class="el-icon--right" size="20"><ArrowRightBold /></el-icon></el-button>
          </div>
          <div class="btn2">
            <el-button type="primary" size="large" round color="transparent">Join Discord <el-icon class="el-icon--right" size="20"><ArrowRightBold /></el-icon></el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
 
<script setup>
import { ref, onMounted, onUnmounted } from "vue";
import { ArrowRightBold } from '@element-plus/icons-vue'
const isEnter1 = ref(false);
const isEnter2 = ref(false);
const delta = ref(0);
const handleScroll = (event) => {
  let scrollY = window.pageYOffset;
  //   console.log(scrollY);
  if (scrollY >= 1645) {
    isEnter1.value = true;
  }
  if (scrollY >= 1832) {
    isEnter2.value = true;
  }
};
onMounted(() => {
  window.addEventListener("scroll", handleScroll, true);
});
onUnmounted(() => {
  window.removeEventListener("scroll", handleScroll);
});
</script>
 
<style lang='scss' scoped>
.enter5 {
  background-color: #000;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100vw;
  height: 918px;
  justify-content: center;
  // .title {
  //   margin: 0 auto;
  //   display: flex;
  //   flex-direction: column;
  //   align-items: center;
  //   margin-top: 200px;
  //   height: 200px;

  //   h1 {
  //     font-size: 50px;
  //     margin-bottom: 20px;
  //   }
  // }
  .back{
    width: 1056px;
    height: 461px;
    background: #0f0f0f;
    border-radius: 30px;
    .card{
      margin-top: 300px;
      border: #22ffd4 1px solid;
      width: 1020px;
      height: 421px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items:center;
      gap: 80px;
      margin: 20px auto;
      border-radius: 20px;
      background: linear-gradient(to top, #000000 0%, #22ffd4 250%);
      .literature{
        display: flex;
        flex-direction: column;
        .title1{
          color: #22ffd4;
          
        }
        .title2{
          margin-top: 10px;
          margin-bottom: 10px;
          font-size: 30px;
          // h1{
          //   font-family: "Furore";
          // }
        }
        .title3{
          color: #ffffffb3;
        }
      }
      .btn{
        display: flex;
        align-items: flex-start;
        gap: 30px;
        .el-button{
          overflow: hidden;
          .el-icon{
            margin-left: 20px;
          }
        }
      }
    }
  }
}
</style>