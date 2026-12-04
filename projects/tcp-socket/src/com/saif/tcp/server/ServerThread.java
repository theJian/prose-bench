package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Handles one client connection using a line-based echo protocol. For example,
 * a line containing {@code hello} produces a reply line containing {@code hello}.
 * A line containing only {@code exit}, in any case, closes the connection
 * without a reply.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker for an accepted connection. Once started, the worker
     * handles the connection and closes the socket when it finishes.
     *
     * @param socket the connected client socket
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /** Serves the connection until the exit command or a read or setup error. */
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
                // At end of stream, readLine returns null and println writes "null".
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
