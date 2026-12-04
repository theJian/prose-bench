package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/** Handles the echo session for one client connection accepted by {@link Main}. */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates the worker for an accepted connection. Call {@link #start()} to
     * serve the client on the worker thread.
     *
     * @param socket connected client socket, which this worker will close
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Reads and echoes client lines until the client sends {@code exit} in any
     * letter case or an I/O exception interrupts the session. Closes the socket
     * when the session ends.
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
