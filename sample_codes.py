# st.metric('Version', '0.4.1')

# st.code(f"""
# Credentials:

# First name: {config['credentials']['usernames']['admin']['first_name']}
# Last name: {config['credentials']['usernames']['admin']['last_name']}
# Username: admin
# Password: {'abc' if 'pp' not in config['credentials']['usernames']['admin'].keys() else config['credentials']['usernames']['admin']['pp']}

# First name: {config['credentials']['usernames']['sampleteacher']['first_name']}
# Last name: {config['credentials']['usernames']['sampleteacher']['last_name']}
# Username: sampleteacher
# Password: {'def' if 'pp' not in config['credentials']['usernames']['sampleteacher'].keys() else config['credentials']['usernames']['sampleteacher']['pp']}
# """
# )

    # kumarstudent:
    #   email: pavankumar@gmail.com
    #   failed_login_attempts: 0
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: false
    #   password: $2b$12$ZJbVWotiliKnoJOBIYeNm.wg33dozj9UkoYl357pe8/l4a2PegcaG
    #   password_hint: Myname@1234
    #   roles:
    #   - student
    # kumarteacher:
    #   email: kumarteacher@gmail.com
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: false
    #   password: $2b$12$gSgjNcYXOMLwFnZm9PHVYOehDF/aJDi3qvDxcwsF2j7dXK3ARlr1S
    #   password_hint: Myname@1234
    #   roles:
    #   - teacher
    # manindrateacher:
    #   email: manindra@gmail.com
    #   failed_login_attempts: 0
    #   first_name: manindra
    #   last_name: bakkathatla
    #   logged_in: false
    #   password: $2b$12$R.LALT0ZoemWp5J30PDfsOqC3PZnMM79JiOw5ABVyzukIza7Av.ei
    #   password_hint: Myname@1234
    #   roles:
    #   - teacher
    # pavanstudent:
    #   email: pavankumargarapati@gmail.com
    #   failed_login_attempts: 3
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: false
    #   password: $2b$12$DIlYHVr1TD1AT3LnOuVK4eNE0LAtaeJ7TO1fox.KDJSMh6.Eo2d16
    #   password_hint: Myname@1234
    #   roles:
    #   - student
    # pavanteacher:
    #   email: pavankumargarapati04@gmail.com
    #   failed_login_attempts: 0
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: false
    #   password: $2b$12$QAUow8m9NYofGwa25RR/ruSVjhrVYfcmIUShJ7GERD1F8rEfXwhm2
    #   password_hint: Myname@1234
    #   roles:
    #   - teacher
    # pkstudent:
    #   email: pk@gmail.com
    #   failed_login_attempts: 0
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: true
    #   password: $2b$12$.ni6Zkka1A65GkH6ISfXS.69yg72ATNKKtupuL9.Z/tHQ2Ufkh7Xu
    #   password_hint: Myname@1234
    #   roles:
    #   - student
    # samplestudent:
    #   email: samplestudent@gmail.com
    #   first_name: Garapati
    #   last_name: Pavan kumar
    #   logged_in: false
    #   password: $2b$12$69wTtMd0KAlVXGAuGGpwU.QWjSpco6sGK.MfvjJ1y2jwMSs3/Qfxm
    #   password_hint: Myname@1234
    #   roles:
    #   - student

# import bcrypt

# new_password = b'admin'  # Replace with the desired password
# hashed_password = bcrypt.hashpw(new_password, bcrypt.gensalt())
# print(hashed_password.decode('utf-8'))