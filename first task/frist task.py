permissions = {
    "doctor": ["diagnose", "prescribe", "view_records", "update_chart"],
    "nurse": ["record_vitals", "view_vitals", "update_status", "administer_meds"],
    "receptionist": ["register_patient", "schedule_appointment", "view_appointments"],
    "patient": ["view_own_profile", "view_own_records", "request_appointment"],
    "adminmanager": ["manage_users", "configure_roles", "generate_reports", "monitor_logs"]
}#من شات الصراحة 🙂 
class user :
    def __init__(self , userid , username , password , email , role):
        self.userid = userid
        self.username = username
        self.password = password
        self.email = email 
        self.role = role

    
    def login_user(self ):
        print(f"{self.username} sussecful login")
    def logout_user(self):
        print(f"{self.username} sussecful logout ")
    def changepassword(self , new_password ):
        self.password = new_password
        print(f"{self.username} password is changed")
    def check_premisson(self, action):
        if action in permissions[self.role]:
            return True
        else :
            print("there is error")
            return False

class doctor(user):
    def __init__(self, userid, username, password, email, doctorid ,specialization , qualifications ):
        super().__init__(userid, username, password, email, "doctor")
        self.dctorid = doctorid
        self.specialization = specialization
        self.qualifications = qualifications
        
        def diagnose(self):
            print(" dector is diagnose the patient")
        def prescribe(self):
            print("dector is prescribing medicine ")
        def viewmedicalrecords(self):
            print("doctor is view medical records")
        def updatepatiaentchart(self):
            print("doctor update the patient chart")

class nurse(user):
    def __init__(self, userid, username, password, email, nurseid , assignedward , vitalslogs):
        super().__init__(userid, username, password, email, "nurse")
        self.nurseid = nurseid
        self.assignedward = assignedward
        self.vitalslogs = vitalslogs

        def recordvitals(self):
            print("nurse is recording patient vitals ")
        def administermeds(self):
            print("nurse is administer meds ")
        def updatestatus(self):
            print("nurse update patient status")
        def viewpatientvitals(self):
            print("nurse is viewing patient vitals")

class receptionist(user):
    def __init__(self, userid, username, password, email, receptionistid , frontdesknum):
        super().__init__(userid, username, password, email, "receptionist")
        self.receptionistid = receptionistid
        self.frontdesknum = frontdesknum

        def registerpatient(self):
            print("receptionist registerpatient a new patient")
        def scheduleappointment(self):
            print("receptionist schedule appointment")
        def viewappointments(self):
            print("receptionist view appointments")


class patient(user):
    def __init__(self, userid, username, password, email, patientid , medicalhistory , treatmentplan , contactinfo):
        super().__init__(userid, username, password, email, "patient")
        self.patientid = patientid
        self.medicalhistory = medicalhistory
        self.treatmentplan = treatmentplan
        self.contactinfo = contactinfo

        def viewmyprofile(self):
            print("patient is viewing their profile")
        def requestappt(self):
            print("patent request an appt")
        def viewmyrecords(self):
            print("patient is view his records")


class adminmanger(user):
    def __init__(self, userid, username, password, email, adminid , systemsetting):
        super().__init__(userid, username, password, email, "adminmanger") 
        self.adminid = adminid
        self.systemsetting =systemsetting

        def manageusers(self):
            print("admin is manaing")
        def configureroles(self):
            print("admin is configuring")
            
        


        