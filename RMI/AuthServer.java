import java.rmi.Naming;
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;
import java.util.HashMap;

public class AuthServer extends UnicastRemoteObject implements AuthInterface {
    private HashMap<String, String> users;

    protected AuthServer() throws RemoteException {
        super();
        users = new HashMap<>();
        users.put("admin", "1234");
        users.put("alice", "password");
        users.put("bob", "qwerty");
    }

    public String authenticate(String username, String password) throws RemoteException {
        if(users.containsKey(username) && users.get(username).equals(password)) {
            return "AUTH_SUCCESS";
        } else {
            return "AUTH_FAILED";
        }
    }

    public static void main(String[] args) {
        try {
            AuthServer server = new AuthServer();
            Naming.rebind("rmi://localhost:1099/AuthService", server);
            System.out.println("[AuthServer] RMI Server is running...");
        } catch(Exception e) {
            e.printStackTrace();
        }
    }
}
