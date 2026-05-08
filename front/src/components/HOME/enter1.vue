<template>
  <div class="enter1">
    <div class="tag">
      <div class="top">
        <div class="line"><span>TRUSTED BY PARTNERS</span></div>
      </div>
    </div>
    <div class="row">
      <a href="#"><img src="../../assets//1.png" /></a>
      <a href="#"><img src="../../assets/2.png" /></a>
      <a href="#"><img src="../../assets/3.png" /></a>
    </div>
    <div class="row row2">
      <a href="#"><img src="../../assets/1.png" /></a>
      <a href="#"><img src="../../assets/2.png" /></a>
      <a href="#"><img src="../../assets/3.png" /></a>
    </div>
    <div class="row">
      <a href="#"><img src="../../assets/4.png" /></a>
      <a href="#"><img src="../../assets/5.png" /></a>
      <a href="#"><img src="../../assets/6.png" /></a>
      <a href="#"><img src="../../assets/7.png" /></a>
    </div>
    <div class="row">
      <a href="#"><img src="../../assets/8.png" /></a>
      <a href="#"><img src="../../assets/9.png" /></a>
    </div>
  </div>
</template>

<script setup>

</script>

<style lang='scss' scoped>
.enter1 {

  background-color: #000;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100vw;
  height: 516px;

  .tag {
    margin: 0 auto;
    display: flex;
    justify-content: center;
    margin-top: 100px;

    .top {
      margin: 0 auto;
      position: relative;
      overflow: hidden;
      text-align: center;
      width: 800px;
      height: 32px;
      font-size: 10px;
      color: #22ffd4;

      .line {

        margin: 0 auto;
        width: 168px;
        height: 32px;
        line-height: 32px;
        z-index: 100;
        background-color: #ffffff36;
        border-radius: 20px;

        span {
          font-family: "Furore";
        }
      }
    }

    .top::before {
      display: block;
      position: absolute;
      content: "";
      background-color: #22ffd4;
      width: 276px;
      height: 1px;
      top: 45%;
      left: 5%;
      z-index: 50;
    }

    .top::after {
      display: block;
      position: absolute;
      content: "";
      background-color: #22ffd4;
      width: 276px;
      height: 1px;
      top: 45%;
      right: 5%;
      z-index: 50;
    }

    margin-bottom: 50px;
  }

  .row {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    width: 1088px;
    height: 50px;
    gap: 10px;
    margin-top: 10px;

    img {
      width: 171px;
      height: 40px;
    }
  }

  .row2 {
    margin-top: 20px;

    img {
      width: 120px;
      height: 40px;
    }
  }

}
</style>