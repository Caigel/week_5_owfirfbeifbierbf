// Vulnerable code
'''
String username = request.getParameter("username");
String query = "SELECT * FROM users WHERE username = '" + username + "'";
Statement stmt = connection.createStatement();
ResultSet rs = stmt.executeQuery(query);

'''

// Secure code

String username = request.getParameter("username");
String sql = "SELECT * FROM users WHERE username = ?";

PreparedStatement ps = connection.prepareStatement(sql);
ps.setString(1, username);

ResultSet rs = ps.executeQuery();
