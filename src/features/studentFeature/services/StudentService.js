import { apiFetch } from "../../auth/Service/authService.js";

export async function getStudentClass() {
    const userid = localStorage.getItem("userid");
    if (!userid) {
        throw new Error("User ID not found in localStorage. Please login first.");
    }

    const response = await apiFetch(`/student/getAllClass?studentId=${userid}`);
    const data = await response.json();
    return data;
}
