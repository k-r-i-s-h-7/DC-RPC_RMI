import java.rmi.Remote;
import java.rmi.RemoteException;

public interface AuthInterface extends Remote {
    String authenticate(String username, String password) throws RemoteException;
}
