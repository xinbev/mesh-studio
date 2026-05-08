<template>
  <!-- https://www.meshy.ai/ -->
  <div class="first">
    <!-- 头部导航条 -->
    <div class="header" @scroll="updateScroll" id="myBox" ref="boxRef">
      <div class="fixed">
        <!-- Logol -->
        <img src="../../assets/logol.png" alt="" />
        <ul class="nav">
          <li><button>Home</button></li>
          <li><button>Feedback</button></li>
        </ul>
        <div class="twobutton">
          <button @click="login_email">START</button>
        </div>
      </div>
    </div>
    <!-- 标题一与解释 -->
    <div class="title element-enter1">
      <h1>3D READY TO POP.</h1>
      <div class="para element-enter1">
        <p>
          Uiickly create your own cartoon characters and generate 3D cartoon assets
        </p>
        <p>with advanced ai technology, and provide convenient animation solutions.</p>
      </div>
    </div>
    <!-- 登陆界面的按钮 -->
    <div class="regist element-enter2">
      <button @click="login_email">LOG IN</button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
const router = useRouter();
function login_email() {
  router.push("/interface");

}


</script>

<style lang='scss' scoped>
.first {
  background: #000;
  position: relative;
  font-family: "Furore";

  .header {
    width: 1407px;
    height: 916px;

    .fixed {
      width: 100%;
      position: fixed;
      top: 0;
      height: 100px;
      z-index: 500;
      display: flex;
      justify-content: space-around;
      align-items: center;
      margin-top: 30px;

      img {
        width: 120px;
        height: 70px;
      }

      button {
        // position: absolute;
        top: 20px;
        right: 20px;
        // border: none;
        border: 1px solid #22ffd4;
        color: #22ffd4;
        background: transparent;
        width: 200px;
        height: 40px;
        border-radius: 0 0 10px 10px;
        font-size: 16px;
        cursor: pointer;
      }

      ul {
        border-radius: 30px;
        margin-left: 90px;
        background: rgb(39, 39, 39);
        width: 700px;
        height: 40px;
        display: flex;
        gap: 10px;
        justify-content: center;
        list-style: none;

        li {
          width: 150px;
          margin-left: 60px;

          button {
            overflow-y: hidden;
            // background-color: #ffffff1f;
            background: rgb(39, 39, 39);
            width: 90px;
            height: 40px;
            border: none;
            color: rgba(255, 255, 255, 0.621);

            padding: 10px;
          }

          button:hover {
            background: #ffffff16;
            border-radius: 30px;
            color: white;
          }
        }
      }

      .twobutton {
        button {
          font-family: "Furore";
          margin-right: 10px;
          color: #22ffd4;
          font-weight: 800;
          font-size: 13px;
        }

        button:hover {
          font-family: "Furore";
          background: #1bcca9;
          color: #e8eff1;
        }
      }
    }
  }

  .mix {
    position: absolute;
    top: 30%;
    left: 43%;

    .b1 {
      background-color: #e8eff1;
      width: 170px;
      height: 30px;
      border-radius: 10px 0 0 10px;

      font-size: 16px;
      border: none;
      font-weight: 600;
      margin-top: 50px;
      border-right: 1px solid rgba(0, 0, 0, 0.151);
      cursor: pointer;
    }

    .b2 {
      background-color: #cae0e4;
      width: 100px;
      height: 30px;
      border-radius: 0px 10px 10px 0px;
      font-size: 16px;
      border: none;
      font-weight: 600;
      margin-top: 50px;
      cursor: pointer;
    }
  }

  .title {
    position: absolute;
    top: 30%;
    left: 15%;

    h1 {
      // color: transparent;
      font-family: "Furore";
      margin-bottom: 5px;
      text-align: center;
      font-size: 120px;
      color: white;
    }

    .para {
      display: flex;
      flex-direction: column;
      align-items: center;
      margin-top: 15px;

      p {
        color: white;
        margin-top: 5px;
        text-align: center;
      }
    }
  }

  .regist {
    top: 55%;
    left: 45%;
    position: absolute;

    // margin-top: 10px;
    button {
      font-family: "Furore";
      background-color: transparent;
      border: 1px #22ffd4 solid;
      color: #22ffd4;
      width: 170px;
      height: 40px;
      border-radius: 0 0 10px 10px;
      font-size: 16px;
      font-weight: 600;
      margin-top: 50px;
      cursor: pointer;
    }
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

  //第二组动画--从下到上
  @keyframes Enter2 {
    0% {
      opacity: 0;
      transform: translateY(50%);
    }

    100% {
      opacity: 100%;
      transform: none;
    }
  }

  .element-enter2 {
    animation-name: Enter2;
    animation-duration: 3s;
  }
}
</style>