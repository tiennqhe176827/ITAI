const API_URL = "http://127.0.0.1:8000"

function getAccessToken() {
    return localStorage.getItem("access_token");
}

function getRefreshToken() {
    return localStorage.getItem("refresh_token");

}

async function getNewAccessToken() {
    const RefreshToken = getRefreshToken();
    if (!RefreshToken) {
        throw new Error("No RefreshToken found.");
    }
    const response = await fetch(`${API_URL}/auth/refresh`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({refresh_token: RefreshToken})
    });
    if (!response.ok) {
        throw new Error("RefreshToken failed.");
    }
    const data = await response.json();
    //Chức năng chính nằm ở dòng này
    localStorage.setItem("access_token", data.access_token)
    return data.access_token;
}

export async function apiFetch(url, options = {}) {
    let token = getAccessToken();
    const config = {
        ...options,
        headers: {
            "Content-Type": "application/json",
            Authorization: token ? `Bearer ${token}` : "",
            ...options.headers,
        },
    };

    let response = await fetch(`${API_URL}${url}`, config);

    if (response.status === 401) {
        try {
            const newAccessToken = await getNewAccessToken();
            config.headers.Authorization = "Bearer " + newAccessToken;
            response = await fetch(`${API_URL}${url}`, config);
        } catch (error) {
            console.error(error + " please try again later");
            logout();
            throw error;
        }
    }

    return response;
}


export async function Login(username, password) {
    const response = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({username: username, password: password})
    })
    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Login failed");
    }
    const data = await response.json();
    localStorage.setItem("access_token", data.access_token);
    localStorage.setItem("refresh_token", data.refresh_token);
    localStorage.setItem("userid", data.userid);
    return data;

}

export function logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
}