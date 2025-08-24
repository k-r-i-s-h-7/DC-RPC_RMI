import java.rmi.Naming;

public class CoordinatorClient {
    public static void main(String[] args) {
        try {
            AuthInterface auth = (AuthInterface) Naming.lookup("rmi://localhost:1099/AuthService");
            System.out.println("[Coordinator] Connected to Auth Server via RMI");

            String response = auth.authenticate("alice", "password");
            System.out.println("[Coordinator] Response: " + response);
        } catch(Exception e) {
            e.printStackTrace();
        }
    }
}

