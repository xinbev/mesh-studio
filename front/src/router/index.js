import { createRouter, createWebHistory } from 'vue-router';
import Home from '@/views/Home.vue';
import user from '@/views/user.vue';
import img2img from '@/views/img2img.vue';
import text2img from '@/views/text2img.vue';
import to3D from '@/views/to3D.vue';
import set from '@/views/set.vue'
import myAssets from '@/views/myAssets.vue'
import module from '@/views/module.vue'
import animation from '@/views/animation.vue';

const routes = [
    {
        path: '/',
        name: 'Home',
        component: Home
    },
    {
        path: '/interface',
        name: 'interface',
        component: () => import('../components/interface_email.vue')
    },
    {
        path: '/user',
        name: 'user',
        component: user,
        redirect: '/user/myAssets',
        children: [
            {
                path: 'myAssets',
                name: 'myAssets',
                component: myAssets
            },
            {
                path: 'img2img',
                name: 'img2img',
                component: img2img,
            }, {
                path: 'text2img',
                name: 'text2img',
                component: text2img,
            }, {
                path: 'to3D',
                name: 'to3D',
                component: to3D,
            }, {
                path: 'set',
                name: 'set',
                component: set,
            }, {
                path: 'module',
                name: 'module',
                component: module,
            }, {
                path: 'animation',
                name: 'animation',
                component: animation,
            }
        ]
    },
    {
        path: '/forget-passwd',
        name: 'forget-passwd',
        component: () => import('../components/HOME/forget-passwd.vue')
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;
