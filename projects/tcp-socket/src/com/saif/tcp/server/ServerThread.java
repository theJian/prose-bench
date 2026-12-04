package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Handles one client connection for the echo server. The accept loop supplies
 * the connected socket, then calls {@link #start()} to serve it on its own thread.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker that takes responsibility for closing the client socket.
     *
     * @param socket the accepted client connection
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each line to the client until it receives a line that lowercases
     * to {@code exit} or encounters an I/O exception. The exit command ends
     * the session without an echo. At end of stream, each read returns
     * {@code null}, so the worker keeps attempting to echo the line {@code null}.
     *
     * <p>Logs the connection and reports I/O errors from serving the client to
     * standard output. Attempts to close the client socket when the session ends.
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
