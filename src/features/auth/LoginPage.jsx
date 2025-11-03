// import React from "react";
// import { MDBContainer, MDBRow, MDBCol, MDBIcon } from "mdb-react-ui-kit";
// import LoginForm from "./Component/LoginForm";
//
// import "./LoginPage.css";
//
// function LoginPage() {
//     return (
//         <MDBContainer fluid>
//             <MDBRow>
//                 <MDBCol sm="6">
//                     <div className="d-flex flex-row ps-5 pt-5">
//                         <MDBIcon fas icon="crow fa-3x me-3" style={{ color: "#709085" }} />
//                         <span className="h1 fw-bold mb-0">Học tin cùng cô Hà</span>
//                     </div>
//
//                     <LoginForm />
//                 </MDBCol>
//
//                 <MDBCol sm="6" className="d-none d-sm-block px-0">
//                     <img
//                         src="https://images.unsplash.com/photo-1523240795612-9a054b0db644?q=80&w=1200&auto=format&fit=crop
// "
//                         alt="Login"
//                         className="w-100 login-image"
//                     />
//                 </MDBCol>
//
//             </MDBRow>
//         </MDBContainer>
//     );
// }
//
// export default LoginPage;

import React from "react";
import { MDBContainer, MDBRow, MDBCol, MDBIcon } from "mdb-react-ui-kit";
import LoginForm from "./Component/LoginForm";
import "./LoginPage.css";

import anh1 from "../../assets/anh1.jpg";
import anh2 from "../../assets/anh2.jpg";
import anh3 from "../../assets/anh3.jpg";

function LoginPage() {
    return (
        <MDBContainer fluid>
            <MDBRow>
                <MDBCol sm="6">
                    <div className="d-flex flex-row ps-5 pt-5">
                        <MDBIcon fas icon="crow fa-3x me-3" style={{ color: "#709085" }} />
                        <span className="h1 fw-bold mb-0">Học tin cùng cô Hà</span>
                    </div>
                    <LoginForm />
                </MDBCol>

                <MDBCol
                    sm="6"
                    className="d-none d-sm-flex align-items-center justify-content-center"
                >
                    <div className="square-container">
                        <div className="cell"><img src={anh1} alt="ảnh 1" /></div>
                        <div className="cell"><img src={anh2} alt="ảnh 2" /></div>
                        <div className="cell"><img src={anh3} alt="ảnh 3" /></div>
                        <div className="cell blue-cell"></div>
                    </div>
                </MDBCol>
            </MDBRow>
        </MDBContainer>
    );
}

export default LoginPage;
