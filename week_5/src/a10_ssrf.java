/* Vulnerable code
'''
if (inputPassword.equals(user.getPassword())) { 
    // Login success
}
'''

fixed code */

import org.mindrot.jbcrypt.BCrypt;

public boolean login(String inputPassword, String storedHash) {
    // storedHash was produced by BCrypt.hashpw(password, BCrypt.gensalt())
    return BCrypt.checkpw(inputPassword, storedHash);
}
