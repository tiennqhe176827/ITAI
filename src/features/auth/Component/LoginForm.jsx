import React, {useState} from "react";
import {MDBBtn, MDBInput} from "mdb-react-ui-kit";
import {Login} from "../Service/authService.js";
import {useNavigate} from "react-router-dom";

function LoginForm() {
    const [userName, setUserName] = useState("");
    const [password, setPassword] = useState("");
    const [errors, setErrors] = useState({email: "", password: ""});
    const navigate = useNavigate();
    const handleLogin = async () => {
        setErrors({email: "", password: ""});

        if (!userName) {
            setErrors((prev) => ({...prev, email: "Email is required"}));
            return;
        }
        if (!password) {
            setErrors((prev) => ({...prev, password: "Password is required"}));
            return;
        }

        try {
            const data = await Login(userName, password);
            console.log("Login success ✅");
             if(data.role==="Admin"){
                 navigate("/adminDashBoard");
             }
            if(data.role==="Student"){
                navigate("/studentDashboard");
            }
            if(data.role==="Teacher"){
                navigate("/adminDashBoard");
            }
        } catch (error) {
            if (error.message.includes("User")) {
                setErrors((prev) => ({...prev, email: error.message}));
            } else if (error.message.includes("password")) {
                setErrors((prev) => ({...prev, password: error.message}));
            }
        }
    };

    return (
        <div className="d-flex flex-column justify-content-center h-custom-2 w-75 pt-4">
            <h3
                className="fw-normal mb-3 ps-5 pb-3"
                style={{letterSpacing: "1px"}}
            >
                Log in
            </h3>

            <div className="mx-5 w-100 mb-2">
                <MDBInput
                    label="Email address"
                    id="formEmail"
                    type="email"
                    size="lg"
                    value={userName}
                    onChange={(e) => setUserName(e.target.value)}
                />
                {errors.email && (
                    <p className="text-danger small ms-1 mt-1">{errors.email}</p>
                )}
            </div>

            <div className="mx-5 w-100 mb-2">
                <MDBInput
                    label="Password"
                    id="formPassword"
                    type="password"
                    size="lg"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                />
                {errors.password && (
                    <p className="text-danger small ms-1 mt-1">{errors.password}</p>
                )}
            </div>

            <MDBBtn
                onClick={handleLogin}
                className="mb-4 px-5 mx-5 w-100"
                color="info"
                size="lg"
            >
                Login
            </MDBBtn>

            <p className="small mb-5 pb-lg-3 ms-5">
                <a className="text-muted" href="#!">
                    Forgot password?
                </a>
            </p>
            <p className="ms-5">
                Don&apos;t have an account?{" "}
                <a href="#!" className="link-info">
                    Register here
                </a>
            </p>
        </div>
    );
}

export default LoginForm;
