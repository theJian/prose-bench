package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/** Handles a single client connection for the TCP echo server. */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker that owns the supplied socket. Call {@link #start()}
     * to serve the client on a separate thread.
     *
     * @param socket the accepted client connection, which the worker closes
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each line to the client. Receiving {@code exit} in any letter case
     * ends the session without an echo. The worker closes the socket when this
     * method exits, including after an I/O error.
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
