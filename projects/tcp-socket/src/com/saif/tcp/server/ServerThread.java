package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Handles one echo session. The listener in {@link Main} supplies the connected
 * socket and calls {@link #start()}. The worker reads and writes on that socket
 * and closes it when the session ends.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker for an accepted connection.
     *
     * @param socket connected socket that the worker takes ownership of
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Reads lines from the client and echoes them on the same socket. A line
     * that lowercases to {@code exit} ends the session without a reply.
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
