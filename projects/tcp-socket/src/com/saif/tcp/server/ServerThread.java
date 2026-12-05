package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/** Handles one client's echo session on a dedicated thread. */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Prepares a session for the listener to launch with {@link #start()}.
     *
     * @param socket accepted client connection that this worker will close
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each received line until the client sends {@code exit} (ignoring
     * case), then closes the socket without echoing the command.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String inputString = input.readLine();
                if (inputString != null && inputString.toLowerCase().equals("exit")) {
                    break;
                }
                // At end of stream, readLine() returns null. This loop keeps
                // trying to print "null" if the peer closes without sending exit.
                output.println(inputString);
            }
        } catch (IOException e) {
            System.out.println("Oops: " + e.getMessage());
        } finally {
            try {
                socket.close();
            } catch (IOException e) {

            }
        }

    }
}
