// 在一个单独的文件中，例如 tokens.js
let accessToken = null;

export const setAccessToken = (token) => {
    accessToken = token;
    console.log(accessToken);
};

export const getAccessToken = () => {

    console.log(accessToken);
    return accessToken;
};
