<template>
    <div class="enter4">
        <div class="title" :class="{ 'element-enter1': isEnter1 }">
            <h1>Community Showcase</h1>
            <p>
                From modeling to texturing,our avant-garde tools superchange your 3D
                workflow
            </p>
        </div>
        <div class="bar">
            <div class="cart">
                <img src="../../assets/4-6.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-7.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-8.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-9.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-1.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-2.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-3.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-4.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-5.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-6.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-7.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-8.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-9.png">
            </div>

        </div>
        <div class="bar">
            <div class="cart">
                <img src="../../assets/4-10.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-11.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-12.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-13.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-14.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-15.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-16.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-17.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-18.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-10.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-11.png">
            </div>
        </div>
        <div class="bar">
            <div class="cart">
                <img src="../../assets/4-19.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-20.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-21.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-22.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-23.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-24.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-25.jpeg">
            </div>
            <div class="cart">
                <img src="../../assets/4-26.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-27.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-19.png">
            </div>
            <div class="cart">
                <img src="../../assets/4-20.png">
            </div>
        </div>

    </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from "vue";
const isEnter1 = ref(false);
const isEnter2 = ref(false);
const delta = ref(0)
const handleScroll = (event) => {
    let scrollY = window.pageYOffset;
    //   console.log(scrollY);
    if (scrollY >= 2645) {
        isEnter1.value = true;
    }
    if (scrollY >= 2832) {
        isEnter2.value = true;
    }
    let last = 4132
    if (scrollY >= 3632 || scrollY <= 3632) {
        delta.value = last - scrollY
        console.log(delta.value);
        const bars = document.querySelectorAll('.bar')
        bars.forEach((item, index) => {
            if (index === 1)
                item.style.transform = "translateX(" + (-delta.value) + "px)"
            else
                item.style.transform = "translateX(" + delta.value + "px)"
        })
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
.enter4 {
    background-color: #000;
    color: #fff;
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100vw;
    height: 1200px;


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

    .bar {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin-top: 20px;
        overflow-x: hidden;

        .cart {

            height: 100%;
            overflow: hidden;
            border-radius: 20px;
            background: #171717;
            border: 2px solid rgb(49, 49, 49);
            padding: 5px;

            img {
                width: 250px;
                height: 90%;
                margin-top: 5%;
                border-radius: 16px;

            }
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
}
</style>