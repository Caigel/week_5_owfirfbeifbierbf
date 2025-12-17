// Vulnerable code sample

'''
public String hashPassword(String password) throws NoSuchAlgorithmException {
    MessageDigest md = MessageDigest.getInstance("MD5");
    md.update(password.getBytes());
    byte[] digest = md.digest();
    return DatatypeConverter.printHexBinary(digest);
}

'''

// Fixed code

import java.security.SecureRandom;
import java.util.Base64;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

public class Passwords {

  public static String hashPasswordPBKDF2(char[] password) throws Exception {
    byte[] salt = new byte[16];
    new SecureRandom().nextBytes(salt);

    int iterations = 210000;      // modern-ish baseline; tune for environment
    int keyLength = 256;

    PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, keyLength);
    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
    byte[] hash = skf.generateSecret(spec).getEncoded();

    return iterations + ":" +
           Base64.getEncoder().encodeToString(salt) + ":" +
           Base64.getEncoder().encodeToString(hash);
  }
}
